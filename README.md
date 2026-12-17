# R4875G1 Triple Rectifier Mount

Mechanical mount for three Huawei R4875G1 rectifier modules used by the 3-phase charger project. The modules stand side by side and are held by three frames:

* **Front holder**: takes the front panel in a recess and has the grooves for the locking and release nubs of the module latch.
* **Middle holder**: supports the module body halfway along its length.
* **Back holder**: takes the end of the module body and the rear card-edge connector with its flange, screw holes and pin holes.

The design is `r4875g1-3phase-charger.sc` (SolidCraft). It is fully parametric: every size and position follows the parameters below.

> **Work in Progress**
>
> Not yet included: the rear connection and wiring compartment, fan mounts, cable routing, and the mounting of the holders to a base or enclosure. Dimensions may still change.

## Coordinate System

| Axis | Direction |
|---|---|
| X | across the modules, the first opening on the left |
| Y | insertion direction: the front face of the front holder is Y = 0, the modules slide in towards +Y |
| Z | up, the modules stand on their long edge |

The holders sit at their assembled positions: front holder Y 0–35, middle holder Y 129–164, back holder Y 258–293.

## Parameters

| Parameter | Default | Meaning |
|---|---|---|
| `PsuCount` | 3 | number of modules side by side |
| `PsuWidth` | 41.2 mm | opening width for the module profile (X) |
| `PsuHeight` | 105.5 mm | opening height for the module profile (Z) |
| `RailNotchHeight` | 4.2 mm | height of the rail notch at each profile corner |
| `RailNotchLeft` / `RailNotchRight` | 2 / 2.1 mm | depth of the rail notches on the left / right side |
| `PsuGap` | 10 mm | web between neighbouring openings |
| `PsuPitch` | `PsuWidth + PsuGap` | distance between neighbouring openings |
| `FrameWidth` | 5 mm | frame around the openings |
| `HolderWidth` / `HolderHeight` | derived | overall holder size: 153.6 × 115.5 mm |
| `FrontHolderDepth`, `MiddleHolderDepth`, `BackHolderDepth` | 35 mm | holder thickness (Y) |
| `EntryChamfer` | 1 mm | lead-in chamfer on the insertion side |
| `FrontPanelWidth` / `FrontPanelHeight` | 42.6 / 107.5 mm | recess for the module front panel |
| `FrontPanelDepth` | 6 mm | front panel thickness, depth of its recess |
| `PsuProfileLength` | 264 mm | module body length behind the front panel |
| `BackPocketDepth` | 12 mm | how far the module body reaches into the back holder |
| `BackHolderY` | derived | entry face of the back holder: 258 mm |
| `MiddleHolderY` | derived | entry face of the middle holder, centred between front and back holder: 129 mm |
| `LockNubOffset` / `LockNubLength` / `LockNubDepth` | 11 / 5.5 / 3 mm | groove for the locking nub, behind the front panel recess |
| `ReleaseNubLength` | 2 mm | groove for the release nub, directly behind the front panel recess |
| `ConnectorWidth` | 86 mm | height of the rear connector opening |
| `ConnectorRecessInset` / `ConnectorRecessOverhang` / `ConnectorRecessDepth` | 26 / 7.66 / 30 mm | connector flange recess in the back holder |
| `ConnectorRecessRadiusLeft` / `ConnectorRecessRadiusRight` | 1.5 / 5 mm | corner radii of the flange recess |
| `ConnectorHoleEdgeDistance` | 4 mm | distance of the connector holes from the connector opening |
| `ConnectorScrewDiameter` / `ConnectorScrewInset` | 3.9 / 5.15 mm | connector screw through holes, from the right opening edge |
| `ConnectorPinDiameter` / `ConnectorPinInset` / `ConnectorPinDepth` | 2.6 / 11.7 / 3 mm | connector pin holes below the recess floor |

The entry chamfers pick their edges by point and cover three openings. After a change of `PsuCount`, the chamfer edges have to be picked again.

## Reference Volumes

| Body | Volume |
|---|---|
| `FrontHolder` | 162 623.96 mm³ |
| `MiddleHolder` | 167 707.10 mm³ |
| `BackHolder` | 208 314.17 mm³ |

The values match the FreeCAD design `3xR48xx_Gehäuse.FCStd`. The back holder is 0.42 mm³ smaller because the 0.1 mm edge fillets of the FreeCAD design are left out.

## Clearance

The openings are 41.2 × 105.5 mm. The upstream model uses 41.4 × 105.8 mm for a printed part, for a module of 40.8 × 105 mm. Check the fit with a test print before printing all holders.

## Files

| File | Content |
|---|---|
| `r4875g1-3phase-charger.sc` | SolidCraft design |
| `export/r4875g1-3phase-charger.step` | STEP export of the three holders, for CAD exchange |
| `export/FrontHolder.3mf`, `export/MiddleHolder.3mf`, `export/BackHolder.3mf` | Bambu Studio print projects, see [Printing](#printing) |
| `tools/make_bambu_projects.py` | builds the print projects from the print-face STLs in `build/` |
| `3xR48xx_Gehäuse.FCStd` | FreeCAD design the SolidCraft model was rebuilt from |
| `Source/huawei-r48xx/` | upstream project with the module and single-holder models |
| `Source/psu-case-front.stl`, `Source/psu-case-back.stl` | closed-mesh exports of the upstream single-module holders |

## Printing

Each holder has its own Bambu Studio project in `export/`: laid on its print face, centred on the plate, with the Bambu Lab P1S 0.4 nozzle printer, the 0.20mm Standard process and Bambu PLA Basic. Bambu Studio opens them as projects, settings included; change the filament or the plate type there as needed.

Every holder lies on its rear face (+Y), so the front panel recess, the module pocket and the connector flange recess open upwards. All three slice without support:

| Project | Print time | Filament |
|---|---|---|
| `FrontHolder.3mf` | about 1.9 h | about 83 g |
| `MiddleHolder.3mf` | about 1.8 h | about 82 g |
| `BackHolder.3mf` | about 2.1 h | about 95 g |

The times and weights are slicer estimates with PLA Basic.

### Rebuilding the print projects

1. In SolidCraft, export each body as binary STL to `build/<Holder>.stl` with `lay_on_print_faces: true` (`file.export_stl`). The print faces are not kept in the saved design, so mark them first with `body.print_face` on the rear face, in the left frame: `FrontHolder` at (2.5, `FrontHolderDepth`, `HolderHeight` / 2), `MiddleHolder` at (2.5, `MiddleHolderY + MiddleHolderDepth`, `HolderHeight` / 2), `BackHolder` at (2.5, `BackHolderY + BackHolderDepth`, `HolderHeight` / 2); with the defaults these are Y = 35, 164 and 293 mm at Z = 57.75 mm.
2. Run `python tools/make_bambu_projects.py`. It centres each holder on the plate and has the Bambu Studio command line write `export/<Holder>.3mf`. It needs Bambu Studio in `C:\Program Files\Bambu Studio` (or the folder in `BAMBU_STUDIO`); it merges the system profiles' `inherits` chains first, because the command line does not.

## Inspiration and Dimensions

The design was inspired by the Huawei R48xx mechanical models from Patrick:

https://github.com/patagonaa/huawei-r48xx

The R48xx dimensions and the mechanical geometry published there are the reference for the module fit and the mounting concept. The upstream project is licensed under the **MIT License**:

```text
Copyright (c) 2024 Patrick
```

Many thanks for publishing the original models and dimensional information.

## License

The models and mechanical designs in this repository are licensed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

Third-party source material remains subject to its respective upstream license: the `Source/huawei-r48xx/` submodule and the meshes exported from it (`Source/psu-case-*.stl`) are covered by the upstream MIT License.
