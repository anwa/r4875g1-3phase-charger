"""Build Bambu Studio project files (.3mf) for the three holders, the rear plate and the three fan adapters.

Input: binary STLs in `build/`, exported from the design laid on their print
faces (`file.export` with `lay_on_print_faces: true`).
Output: `export/<Part>.3mf`, written by the Bambu Studio command line with the
P1S 0.4 nozzle printer, the 0.20 mm Standard process, Bambu PETG HF and the
textured PEI plate, so Bambu Studio opens them as projects and keeps the print
settings.

Each part is moved so its footprint is centred on the 256 x 256 mm bed; Bambu
Studio's own arrange step would turn it.

All parts print with WALL_LOOPS walls instead of the profile's two. Every
threaded insert hole gets a cylindrical modifier volume (INSERT_ZONE_DIAMETER,
reaching INSERT_ZONE_OVERRUN past both ends of the hole) with 100 % infill and
INSERT_ZONE_WALL_LOOPS walls, so the inserts sit in solid plastic. The command
line cannot add modifiers, so they are written into the exported project. The
holes are found in the exported mesh as full circles of INSERT_HOLE_DIAMETER;
INSERT_HOLES gives the count each part must have.

Usage: python tools/make_bambu_projects.py
The Bambu Studio folder can be set with the BAMBU_STUDIO environment variable.
"""

import json
import math
import os
import re
import struct
import subprocess
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

PARTS = ["FrontHolder", "MiddleHolder", "BackHolder", "RearPlate", "FanAdapterFront", "FanAdapterMiddle", "FanAdapterBack"]
BED_CENTRE = (128.0, 128.0)
WALL_LOOPS = 3
INSERT_HOLE_DIAMETER = 5.4
INSERT_HOLES = {
    "FrontHolder": 5, "MiddleHolder": 7, "BackHolder": 7, "RearPlate": 5,
    "FanAdapterFront": 4, "FanAdapterMiddle": 4, "FanAdapterBack": 4,
}
INSERT_ZONE_DIAMETER = 12.0
INSERT_ZONE_OVERRUN = 2.0
INSERT_ZONE_SETTINGS = {"sparse_infill_density": "100%", "wall_loops": "4"}
INSERT_ZONE_SEGMENTS = 48

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
EXPORT = ROOT / "export"
STUDIO = Path(os.environ.get("BAMBU_STUDIO", r"C:\Program Files\Bambu Studio"))
PROFILES = STUDIO / "resources" / "profiles" / "BBL"
MACHINE = PROFILES / "machine" / "Bambu Lab P1S 0.4 nozzle.json"
PROCESS = PROFILES / "process" / "0.20mm Standard @BBL X1C.json"
FILAMENT = PROFILES / "filament" / "Bambu PETG HF @BBL P1S 0.4 nozzle.json"
BED_TYPE = "Textured PEI Plate"


def flatten_profile(path: Path, dst: Path, overrides: dict | None = None) -> Path:
    """Write a Bambu system profile with its `inherits` chain merged in.

    The command line does not follow `inherits`, so a profile given as it is
    leaves every inherited setting at its default (a 200 x 200 mm bed, for one).
    """
    chain = []
    current = path
    while True:
        data = json.loads(current.read_text(encoding="utf-8"))
        chain.append(data)
        parent = data.get("inherits")
        if not parent:
            break
        found = list((PROFILES / path.parent.name).rglob(f"{parent}.json"))
        if not found:
            raise FileNotFoundError(f"{path.name}: parent profile {parent} not found")
        current = found[0]
    merged = {}
    for data in reversed(chain):
        merged.update(data)
    merged.pop("inherits", None)
    merged["name"] = chain[0]["name"]
    merged.update(overrides or {})
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(merged, indent=4), encoding="utf-8")
    return dst


def centre_on_bed(src: Path, dst: Path) -> None:
    """Copy a binary STL, moved so its XY bounding box is centred on the bed."""
    data = bytearray(src.read_bytes())
    count = struct.unpack_from("<I", data, 80)[0]
    if len(data) != 84 + 50 * count:
        raise ValueError(f"{src} is not a binary STL")
    lo = [float("inf")] * 2
    hi = [float("-inf")] * 2
    for i in range(count):
        v = struct.unpack_from("<9f", data, 84 + 50 * i + 12)
        for k in range(2):
            lo[k] = min(lo[k], v[k], v[3 + k], v[6 + k])
            hi[k] = max(hi[k], v[k], v[3 + k], v[6 + k])
    dx = BED_CENTRE[0] - (lo[0] + hi[0]) / 2
    dy = BED_CENTRE[1] - (lo[1] + hi[1]) / 2
    for i in range(count):
        off = 84 + 50 * i + 12
        v = list(struct.unpack_from("<9f", data, off))
        for j in range(3):
            v[3 * j] += dx
            v[3 * j + 1] += dy
        struct.pack_into("<9f", data, off, *v)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(bytes(data))


def read_mesh(model: str) -> tuple[list, list]:
    """Vertices and triangles of the single mesh in a Bambu object file."""
    verts = [tuple(map(float, m)) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', model)]
    tris = [tuple(map(int, m)) for m in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', model)]
    return verts, tris


def fit_circle(pts: list) -> tuple[float, float, float] | None:
    """Least squares circle through 2D points: centre and radius."""
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    a = [(p[0] - mx, p[1] - my) for p in pts]
    suu = sum(x * x for x, _ in a)
    svv = sum(y * y for _, y in a)
    suv = sum(x * y for x, y in a)
    r1 = sum(x * (x * x + y * y) for x, y in a) / 2
    r2 = sum(y * (x * x + y * y) for x, y in a) / 2
    det = suu * svv - suv * suv
    if abs(det) < 1e-12:
        return None
    uc = (r1 * svv - r2 * suv) / det
    vc = (r2 * suu - r1 * suv) / det
    return mx + uc, my + vc, math.sqrt(uc * uc + vc * vc + (suu + svv) / n)


def find_holes(verts: list, tris: list, diameter: float) -> list[dict]:
    """Axis-parallel cylindrical holes of one diameter in a mesh.

    Every vertex of a facet that is roughly parallel to an axis votes for the
    point one radius along the facet normal, which is the hole axis when the
    facet lies on the wall of a hole of that radius. Each well-voted point is
    checked with a circle fit; a hole must be closed all round, and coaxial
    holes are told apart by the gap between them along the axis.
    """
    r = diameter / 2
    found = []
    for ax in range(3):
        u, w = [k for k in range(3) if k != ax]
        votes = Counter()
        members = defaultdict(set)
        for t in tris:
            p = [verts[i] for i in t]
            e1 = [p[1][k] - p[0][k] for k in range(3)]
            e2 = [p[2][k] - p[0][k] for k in range(3)]
            n = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
            length = math.sqrt(sum(c * c for c in n))
            if length < 1e-12 or abs(n[ax]) / length > 0.3:
                continue
            side = math.hypot(n[u], n[w])
            nu, nw = n[u] / side, n[w] / side
            for i in t:
                q = verts[i]
                key = (round((q[u] + nu * r) * 2), round((q[w] + nw * r) * 2))
                votes[key] += 1
                members[key].add(i)
        for key, count in votes.most_common():
            if count < 20:
                break
            cu, cw = key[0] / 2, key[1] / 2
            idx = set()
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    idx |= members.get((key[0] + dx, key[1] + dy), set())
            pts = sorted(
                ((verts[i][u], verts[i][w], verts[i][ax]) for i in idx
                 if abs(math.hypot(verts[i][u] - cu, verts[i][w] - cw) - r) < 0.4),
                key=lambda p: p[2],
            )
            segments, current = [], []
            for p in pts:
                if current and p[2] - current[-1][2] > 1.0:
                    segments.append(current)
                    current = []
                current.append(p)
            if current:
                segments.append(current)
            for seg in segments:
                fit = None
                for _ in range(3):
                    if len(seg) < 12:
                        break
                    fit = fit_circle(seg)
                    if not fit:
                        break
                    seg = [p for p in seg if abs(math.hypot(p[0] - fit[0], p[1] - fit[1]) - r) < 0.05]
                if not fit or len(seg) < 12 or abs(fit[2] - r) > 0.03:
                    continue
                cx, cy = fit[0], fit[1]
                sectors = {int((math.degrees(math.atan2(p[1] - cy, p[0] - cx)) % 360) // 10) for p in seg}
                if len(sectors) < 33:
                    continue
                span = (min(p[2] for p in seg), max(p[2] for p in seg))
                if any(h["axis"] == ax and math.hypot(cx - h["centre"][0], cy - h["centre"][1]) < 0.3
                       and span[0] < h["span"][1] and h["span"][0] < span[1] for h in found):
                    continue
                found.append({"axis": ax, "centre": (cx, cy), "span": span})
    return found


def cylinder_mesh(hole: dict, diameter: float, overrun: float, segments: int) -> tuple[list, list]:
    """Closed cylinder around a hole, outward facing, in the mesh's coordinates."""
    ax = hole["axis"]
    u, w = [k for k in range(3) if k != ax]
    a0, a1 = hole["span"][0] - overrun, hole["span"][1] + overrun
    r = diameter / 2

    def point(cu: float, cw: float, a: float) -> tuple:
        p = [0.0, 0.0, 0.0]
        p[u], p[w], p[ax] = cu, cw, a
        return tuple(p)

    cx, cy = hole["centre"]
    verts = []
    for a in (a0, a1):
        for k in range(segments):
            t = 2 * math.pi * k / segments
            verts.append(point(cx + r * math.cos(t), cy + r * math.sin(t), a))
    verts += [point(cx, cy, a0), point(cx, cy, a1)]
    bottom, top = 2 * segments, 2 * segments + 1
    tris = []
    for k in range(segments):
        b0, b1 = k, (k + 1) % segments
        t0, t1 = b0 + segments, b1 + segments
        tris += [(b0, b1, t1), (b0, t1, t0), (bottom, b1, b0), (top, t0, t1)]
    if ax == 1:  # (x, z, y) is a mirrored frame: turn the facets back outwards
        tris = [(a, c, b) for a, b, c in tris]
    return verts, tris


def mesh_xml(object_id: int, uuid: str, verts: list, tris: list) -> str:
    lines = [f'  <object id="{object_id}" p:UUID="{uuid}" type="model">', "   <mesh>", "    <vertices>"]
    lines += [f'     <vertex x="{x:.6f}" y="{y:.6f}" z="{z:.6f}"/>' for x, y, z in verts]
    lines += ["    </vertices>", "    <triangles>"]
    lines += [f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in tris]
    lines += ["    </triangles>", "   </mesh>", "  </object>"]
    return "\n".join(lines) + "\n"


def add_insert_modifiers(project: Path, expected: int) -> int:
    """Add a reinforcing modifier around every insert hole of a Bambu project."""
    with zipfile.ZipFile(project) as z:
        entries = {i.filename: z.read(i.filename) for i in z.infolist()}
    objects = entries["3D/Objects/object_1.model"].decode()
    model = entries["3D/3dmodel.model"].decode()
    settings = entries["Metadata/model_settings.config"].decode()

    holes = find_holes(*read_mesh(objects), INSERT_HOLE_DIAMETER)
    if len(holes) != expected:
        raise RuntimeError(f"{project.name}: found {len(holes)} insert holes, expected {expected}")

    meshes = ""
    for n, hole in enumerate(holes, start=2):
        verts, tris = cylinder_mesh(hole, INSERT_ZONE_DIAMETER, INSERT_ZONE_OVERRUN, INSERT_ZONE_SEGMENTS)
        meshes += mesh_xml(n, f"{n:08x}-81cb-4c03-9d28-80fed5dfa1dc", verts, tris)
    objects = objects.replace("  </resources>", meshes + "  </resources>", 1) if "  </resources>" in objects \
        else objects.replace(" </resources>", meshes + " </resources>", 1)

    # The assembled object takes the id after the meshes; every mesh is a component.
    main_id = len(holes) + 2
    component = re.search(r"<component [^>]*/>", model).group(0)
    transform = re.search(r'transform="([^"]+)"', component).group(1)
    components = [component]
    for n in range(2, main_id):
        components.append(
            f'<component p:path="/3D/Objects/object_1.model" objectid="{n}" '
            f'p:UUID="{n:04x}0000-b206-40ff-9872-83e8017abed1" transform="{transform}"/>'
        )
    model = model.replace(component, "\n    ".join(components), 1)
    model = re.sub(r'<object id="\d+"', f'<object id="{main_id}"', model, count=1)
    model = re.sub(r'<item objectid="\d+"', f'<item objectid="{main_id}"', model, count=1)

    matrix = re.search(r'<metadata key="matrix" value="([^"]+)"/>', settings).group(1)
    parts = ""
    for n in range(2, main_id):
        parts += f'    <part id="{n}" subtype="modifier_part">\n'
        parts += f'      <metadata key="name" value="InsertReinforcement{n - 1}"/>\n'
        parts += f'      <metadata key="matrix" value="{matrix}"/>\n'
        for key, value in INSERT_ZONE_SETTINGS.items():
            parts += f'      <metadata key="{key}" value="{value}"/>\n'
        parts += "    </part>\n"
    settings = re.sub(r'<object id="\d+">', f'<object id="{main_id}">', settings, count=1)
    settings = settings.replace("  </object>", parts + "  </object>", 1)

    entries["3D/Objects/object_1.model"] = objects.encode()
    entries["3D/3dmodel.model"] = model.encode()
    entries["Metadata/model_settings.config"] = settings.encode()
    with zipfile.ZipFile(project, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in entries.items():
            z.writestr(name, data)
    return len(holes)


def main() -> int:
    for path in (STUDIO / "bambu-studio.exe", MACHINE, PROCESS, FILAMENT):
        if not path.exists():
            print(f"missing: {path}", file=sys.stderr)
            return 1
    machine = flatten_profile(MACHINE, BUILD / "profiles" / MACHINE.name)
    process = flatten_profile(PROCESS, BUILD / "profiles" / PROCESS.name, {"wall_loops": str(WALL_LOOPS)})
    filament = flatten_profile(FILAMENT, BUILD / "profiles" / FILAMENT.name)
    for part in PARTS:
        stl = BUILD / part / f"{part}.stl"
        centre_on_bed(BUILD / f"{part}.stl", stl)
        out = EXPORT / f"{part}.3mf"
        out.unlink(missing_ok=True)
        subprocess.run(
            [
                str(STUDIO / "bambu-studio.exe"),
                "--arrange", "0",
                "--orient", "0",
                "--load-settings", f"{machine};{process}",
                "--load-filaments", str(filament),
                "--curr-bed-type", BED_TYPE,
                "--export-3mf", str(out),
                str(stl),
            ],
            check=True,
            cwd=BUILD,
        )
        if not out.exists():
            print(f"Bambu Studio wrote no {out}", file=sys.stderr)
            return 1
        holes = add_insert_modifiers(out, INSERT_HOLES[part])
        print(f"{out.relative_to(ROOT)}: {out.stat().st_size} bytes, {holes} insert modifiers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
