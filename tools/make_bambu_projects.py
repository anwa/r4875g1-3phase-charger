"""Build Bambu Studio project files (.3mf) for the three holders, the rear plate and the three fan adapters.

Input: binary STLs in `build/`, exported from the design laid on their print
faces (`file.export` with `lay_on_print_faces: true`).
Output: `export/<Part>.3mf`, written by the Bambu Studio command line with the
P1S 0.4 nozzle printer, the 0.20 mm Standard process and Bambu PLA Basic, so
Bambu Studio opens them as projects and keeps the print settings.

Each part is moved so its footprint is centred on the 256 x 256 mm bed; Bambu
Studio's own arrange step would turn it.

Usage: python tools/make_bambu_projects.py
The Bambu Studio folder can be set with the BAMBU_STUDIO environment variable.
"""

import json
import os
import struct
import subprocess
import sys
from pathlib import Path

PARTS = ["FrontHolder", "MiddleHolder", "BackHolder", "RearPlate", "FanAdapterFront", "FanAdapterMiddle", "FanAdapterBack"]
BED_CENTRE = (128.0, 128.0)

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
EXPORT = ROOT / "export"
STUDIO = Path(os.environ.get("BAMBU_STUDIO", r"C:\Program Files\Bambu Studio"))
PROFILES = STUDIO / "resources" / "profiles" / "BBL"
MACHINE = PROFILES / "machine" / "Bambu Lab P1S 0.4 nozzle.json"
PROCESS = PROFILES / "process" / "0.20mm Standard @BBL X1C.json"
FILAMENT = PROFILES / "filament" / "Bambu PLA Basic @BBL P1S 0.4 nozzle.json"


def flatten_profile(path: Path, dst: Path) -> Path:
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


def main() -> int:
    for path in (STUDIO / "bambu-studio.exe", MACHINE, PROCESS, FILAMENT):
        if not path.exists():
            print(f"missing: {path}", file=sys.stderr)
            return 1
    machine = flatten_profile(MACHINE, BUILD / "profiles" / MACHINE.name)
    process = flatten_profile(PROCESS, BUILD / "profiles" / PROCESS.name)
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
                "--export-3mf", str(out),
                str(stl),
            ],
            check=True,
            cwd=BUILD,
        )
        if not out.exists():
            print(f"Bambu Studio wrote no {out}", file=sys.stderr)
            return 1
        print(f"{out.relative_to(ROOT)}: {out.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
