# R4875G1 Triple Rectifier Mount

![The assembled mount from the front: front, middle and back holder, the rear plate with the gland threads and the WAGO shelves, and the fan adapters below](docs/images/assembly-front.png)

Mechanical mount for three Huawei R4875G1 rectifier modules used by the 3-phase charger project. The modules stand side by side and are held by three frames, a rear plate carries the cable glands, three fan adapters close the bottom and a perforated aluminium sheet covers the top:

* **Front holder**: takes the front panel in a recess and has the grooves for the locking and release nubs of the module latch.
* **Middle holder**: supports the module body halfway along its length.
* **Back holder**: takes the end of the module body and the rear card-edge connector with its flange, screw holes and pin holes.
* **Rear plate**: closes the wiring space behind the back holder. It has the outline and depth of the holders, one opening across all modules without the webs, and a closed 10 mm back wall with modelled threads for six PG11 cable glands and one M25x1.5 gland for the mains cable. Snap-in spring shelves at the bottom of its back wall hold the WAGO 221 lever nuts that distribute the mains supply.
* **Fan adapters**: three 12 mm plates under the four parts, each carrying an ARCTIC S12038-8K fan (120 × 120 × 38 mm) below one of the gaps between the parts. They meet in the middle of the middle and the back holder (front 146.5 mm, middle 129 mm, back 146.5 mm long), so together they end flush with the front holder and the rear plate. Each is screwed into two parts. The fan sits 1 mm deep in a pocket in the underside. A conical air duct leads from the fan (Ø 116 mm) through the adapter and 6 mm up into the bottoms of the parts, where it ends on their faces at the width of the gap (94 mm), so the bottoms of the parts no longer stand as flat ledges over the fan.
* **Sheet recess**: the tops of the four parts are lowered by the sheet thickness inside a 2 mm rim, so a perforated aluminium sheet of 149.6 × 418 mm lies flush in them.

The design is `r4875g1-3phase-charger.sc` (SolidCraft). It is fully parametric: every size and position follows the parameters below.

> **Work in Progress**
>
> Not yet included: cable routing and the mounting of the assembly to a base or enclosure. Dimensions may still change.

![The mount from behind and below: the rear plate with six PG11 threads and one M25x1.5 thread, and the three fan adapters with their fan pockets, air ducts and counterbored screw holes](docs/images/assembly-rear-bottom.png)

## Coordinate System

| Axis | Direction |
|---|---|
| X | across the modules, the first opening on the left |
| Y | insertion direction: the front face of the front holder is Y = 0, the modules slide in towards +Y |
| Z | up, the modules stand on their long edge |

The parts sit at their assembled positions, with the same gap of 94 mm (`HolderGap`) between each pair: front holder Y 0–35, middle holder Y 129–164, back holder Y 258–293, rear plate Y 387–422. The rear plate opens towards the back holder; its back wall is at Y 412–422. The parts are 129.5 mm high (Z 0–129.5); the fan adapters lie below them at Z −12–0, front Y 0–146.5, middle 146.5–275.5, back 275.5–422.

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
| `FrameWidth` | 5 mm | side frames left and right of the openings |
| `FrameBottom` / `FrameTop` | derived | bottom and top frame: `InsertHoleDepth + InsertFloor` (11 mm) and `SheetThickness + InsertHoleDepth + InsertFloor` (13 mm), thick enough for the threaded inserts |
| `HolderWidth` / `HolderHeight` | derived | overall holder size: 153.6 × 129.5 mm |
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
| `HolderGap` | derived | gap between neighbouring parts, the same for all four, taken from the gap between front and middle holder: 94 mm |
| `RearPlateY` | derived | open face of the rear plate, one `HolderGap` behind the back holder: 387 mm |
| `RearPlateDepth` | 35 mm | rear plate thickness (Y) |
| `RearWallThickness` | 10 mm | closed back wall that carries the gland threads |
| `GlandTopDistance` / `GlandRowPitch` | `FrameTop + 15 mm` / 32 mm | upper PG11 row below the top of the rear plate (28 mm), and the distance down to the lower row; it follows the top frame so the glands stay level with the DC tabs |
| `GlandEdgeDistance` | 23 mm | right PG11 column (seen from the front, +X) from the right edge of the rear plate |
| `MainsGlandX` / `MainsGlandZ` | derived | M25x1.5 mains gland centre: halfway between the right and the middle DC gland columns (105 mm), and halfway between the lower DC gland threads and the top of the lever nuts (42.8 mm) |
| `Pg11ThreadDiameter` | 18.6 mm | major diameter of the Pg 11 thread (DIN 40430), used to place the mains gland |
| `LeverNutWidth5` / `LeverNutWidth3` / `LeverNutWidth2` | 30 / 18.8 / 13.1 mm | width of a WAGO 221-415, 221-413 and 221-412 (datasheets) |
| `LeverNutDepth` / `LeverNutHeight` | 18.6 / 8.4 mm | lever nut length from wire entry to back, and height (datasheets) |
| `LeverNutWidthFit` / `LeverNutHeightFit` | −0.2 / −0.4 mm | pocket size minus lever nut size: a press fit, tighter than the reference holder (−0.1 / −0.2 mm), which was loose in print |
| `LeverNutPocketDepth` | 3.3 mm | depth of the pockets in the back wall that take the back end of the lever nuts |
| `LeverNutShelfThickness` | 3 mm | thickness of the spring shelves the lever nuts lie on |
| `LeverNutSpringGap` / `LeverNutSpringSlotDepth` | 3 / 4.8 mm | free space below the shelves, and the slot under them into the back wall that lengthens the spring |
| `LeverNutBeadRadius` / `LeverNutBeadOffset` | 1.5 / 1 mm | snap bead at the shelf tip, and its centre's distance in front of the lever nut; a smaller distance holds tighter |
| `LeverNutGap` | 3 mm | gap between neighbouring shelves |
| `InsertHoleDiameter` / `InsertHoleDepth` / `InsertFloor` | 5.4 / 9.5 / 1.5 mm | holes for the ruthex RX-M4x8.1 threaded inserts (ruthex: 5.6 mm, at least 9.1 mm deep; 5.4 mm is the drill used), and the material left below a blind hole |
| `SheetThickness` / `SheetRim` | 2 / 2 mm | depth of the sheet recess in the tops, and the rim around it at the outer edges |
| `SheetScrewEdge` | 7 mm | sheet screws from the long sheet edges |
| `FanSize` / `FanHolePitch` | 120 / 105 mm | fan frame size and hole pitch (ARCTIC spec sheet) |
| `FanRecess` / `FanPocketClearance` | 1 / 0.25 mm | depth of the fan pocket in the adapter underside, and the clearance on each side of the fan frame |
| `FanDuctInletDiameter` / `FanDuctTopHeight` | 116 / 6 mm | air duct diameter at the fan (assumed from the fan's inner frame), and how far the duct reaches up into the parts; its top diameter is `HolderGap` |
| `AdapterThickness` | 12 mm | thickness of the fan adapters |
| `AdapterScrewX` | derived | adapter screws from the side edges, centred in the strip beside the fan: 8.4 mm |
| `AdapterScrewLength` / `ScrewEngagement` | 16 / 8 mm | M4 screw length for the adapters, and how far it reaches into the insert |
| `WasherDiameter` / `WasherThickness` / `HeadGap` | 9 / 0.85 / 0.5 mm | washer under the adapter screws, and the room around it in the counterbore |
| `AdapterCounterboreDepth` | derived | `AdapterThickness - (AdapterScrewLength - WasherThickness - ScrewEngagement)`: 4.85 mm, room for head (3.9 mm) and washer |
| `AdapterSplitFront` / `AdapterSplitBack` | derived | joints between the adapters, in the middle of the middle and the back holder: 146.5 / 275.5 mm |
| `FanFrontY` / `FanMiddleY` / `FanBackY` | derived | fan centres in the middle of the three gaps: 82 / 211 / 340 mm |
| `LeverNutPocket5`, `LeverNutPocket3`, `LeverNutPocket2`, `LeverNutPocketHeight`, `LeverNutRowRight`, `LeverNutRowWidth`, `LeverNutRowLeft`, `LeverNutWallY`, `LeverNutBeadY`, `LeverNutShelfTop`, `LeverNutXL2`, `LeverNutXL3`, `LeverNutXN`, `LeverNutXPE` | derived | pocket sizes and the positions of the shelves, beads and pockets |

The module connector stands at the +X side of each opening with its two DC tabs at the top and the AC tabs at the bottom. The PG11 glands for the 25 mm² DC cables therefore sit in the upper half, so the stiff cables leave the connectors as straight as possible: `PsuCount` columns at the module pitch `PsuPitch`, the right one `GlandEdgeDistance` from the right edge (seen from the front), in two rows (X 130.6, 79.4 and 28.2 mm at Z 101.5 and 69.5 mm). The columns are deliberately not symmetric to the plate. The M25x1.5 mains gland sits between the right and the middle DC gland columns, halfway between the lower DC glands and the lever nuts (X 105, Z 42.8 mm). The threads are modelled Pg 11 threads (DIN 40430) and a modelled M25x1.5 thread (ISO 965 class 8H, the widest class, as play for printing) cut into the back wall, so the glands screw straight into the print without a lock nut. The M25 gland takes the H07RN-F 5G2.5 mains cable (about 15–17 mm outside diameter); check that its clamping range covers the cable. The PG11 glands clamp the 25 mm² DC cables of 6.7 mm outside diameter. The layout leaves room for glands with SW 22 (PG11) and up to SW 33 (M25).

The mains supply is distributed on WAGO 221 lever nuts: L1 on a 221-413, L2 and L3 on a 221-412 each, N and PE on a 221-415 each (sizes from the WAGO datasheets). They sit in one row at the bottom of the back wall, centred in the rear plate, from left to right (seen from the front) L1, L2, L3, N, PE (from X 18.8, 40.4, 56.3, 72.2 and 105 mm, on shelves at Z 17 mm), each with its levers up and its wire entries towards the modules. The holding principle is taken from the user's reference holder `Wagoklemme_221_Halter_v8`: each lever nut lies on its own 3 mm spring shelf that sticks out of the back wall, its back end in a 3.3 mm pocket in the wall, and a 1.5 mm round bead at the shelf tip snaps over its front end. A gap below each shelf and a slot under it into the back wall let the shelf flex; 3 mm gaps between the shelves let each flex on its own. The pockets are 0.2 mm narrower and 0.4 mm lower than the lever nuts, and the bead sits 0.2 mm closer to them than in the reference holder, whose fit was loose in print. If they sit too tight or too loose, change `LeverNutWidthFit`, `LeverNutHeightFit` or `LeverNutBeadOffset`.

### Fans, Adapters and Sheet

All screws are M4 cap screws (head 6.4 × 3.9 mm) in ruthex RX-M4x8.1 threaded inserts. The top and bottom frames of the four parts are thick enough for the inserts, so the openings, the rails and everything above them sit 6 mm higher than in v0.5.

| Joint | Inserts | Screw |
|---|---|---|
| Fan adapter to the parts | in the bottoms of the parts: front holder and rear plate 2 each, middle and back holder 4 each (2 for each adapter), at `AdapterScrewX` from the side edges | M4x16 with washer 9 × 0.85 mm from below, head in a Ø 10 × 4.85 mm counterbore, 8 mm into the insert |
| Fan to the adapter | 4 per adapter, in the floor of the fan pocket at the fan hole pitch of 105 mm | M4x12 through the 5 mm fan flange, 7 mm into the insert (M4x10: 5 mm); the hole is 9.5 mm deep |
| Sheet to the parts | 3 per part in the floor of the sheet recess, at X 9, 76.8 and 144.6 mm, in the middle of each part's depth | M4x10 through a 2 mm sheet, 8 mm into the insert (M4x8: 6 mm) |

The adapter screws lie beside the fans, so they stay reachable with the fans mounted. A 1.5 mm sheet lies 0.5 mm below the rim.

### Bill of Materials

| Qty | Item | Use |
|---|---|---|
| 36 | ruthex RX-M4x8.1 threaded insert (hole Ø 5.4 mm, 9.5 mm deep) | 12 adapter screws, 12 fan screws, 12 sheet screws |
| 12 | M4x16 cap screw | fan adapters to the parts |
| 12 | washer 9 × 0.85 mm (M4) | under the adapter screws |
| 12 | M4x12 cap screw | fans to the adapters |
| 12 | M4x10 cap screw | sheet to the parts |
| 3 | ARCTIC S12038-8K fan, 120 × 120 × 38 mm | one per adapter |
| 1 | perforated aluminium sheet 149.6 × 418 × 2 mm (1.5 mm fits) | top cover, 12 holes Ø 4.5 mm as above |
| 6 | PG11 cable gland (SW 22) | DC cables, 6.7 mm outside diameter |
| 1 | M25x1.5 cable gland, clamping range to suit the cable (about 15–17 mm) | mains cable H07RN-F 5G2.5 |
| 1 | WAGO 221-413 | L1 |
| 2 | WAGO 221-412 | L2, L3 |
| 2 | WAGO 221-415 | N, PE |

## Reference Volumes

| Body | Volume |
|---|---|
| `FrontHolder` | 226 684.33 mm³ |
| `MiddleHolder` | 230 491.75 mm³ |
| `BackHolder` | 271 098.82 mm³ |
| `RearPlate` | 287 677.53 mm³ |
| `FanAdapterFront` | 150 090.82 mm³ |
| `FanAdapterMiddle` | 117 834.82 mm³ |
| `FanAdapterBack` | 150 090.82 mm³ |

Up to v0.4.0 the three holders matched the FreeCAD design `3xR48xx_Gehäuse.FCStd` the model was rebuilt from (it is no longer in the repository but remains in its Git history). Since v0.6.0 they differ from it by the thicker top and bottom frames, the sheet recess, the insert holes and the air ducts.

## Clearance

The openings are 41.2 × 105.5 mm. The upstream model uses 41.4 × 105.8 mm for a printed part, for a module of 40.8 × 105 mm. Check the fit with a test print before printing all holders.

## Files

| File | Content |
|---|---|
| `r4875g1-3phase-charger.sc` | SolidCraft design |
| `export/r4875g1-3phase-charger.step` | STEP export of all seven parts, for CAD exchange |
| `export/FrontHolder.3mf`, `export/MiddleHolder.3mf`, `export/BackHolder.3mf`, `export/RearPlate.3mf`, `export/FanAdapterFront.3mf`, `export/FanAdapterMiddle.3mf`, `export/FanAdapterBack.3mf` | Bambu Studio print projects, see [Printing](#printing) |
| `docs/images/assembly-front.png`, `docs/images/assembly-rear-bottom.png` | renders of the assembly from SolidCraft |
| `tools/make_bambu_projects.py` | builds the print projects from the print-face STLs in `build/` |

## Printing

Each part has its own Bambu Studio project in `export/`: laid on its print face, centred on the plate, with the Bambu Lab P1S 0.4 nozzle printer, the 0.20mm Standard process and Bambu PLA Basic. Bambu Studio opens them as projects, settings included; change the filament or the plate type there as needed.

The projects print with 3 walls instead of the profile's 2, for the gland threads, the lever nut shelves and the thin frames. Every threaded insert hole sits in a cylindrical modifier `InsertReinforcement<n>` (Ø 12 mm, 2 mm past both ends of the hole) with 100 % infill and 4 walls, so the inserts are pressed into solid plastic instead of the 15 % infill: 5 in the front holder and the rear plate, 7 in the middle and the back holder, 4 in each fan adapter. They are listed below the part in Bambu Studio's object list and can be changed or removed there.

Every holder lies on its rear face (+Y), so the front panel recess, the module pocket and the connector flange recess open upwards. The rear plate lies on the outer face of its back wall, so its cavity opens upwards, the gland threads stand vertical and the lever nut shelves stand upright, as the reference holder prints its spring walls. The insert holes of the holders and the rear plate run horizontally in this position. The fan adapters lie on their top face (the side towards the parts), so the counterbores, the fan pocket and the fan insert holes open upwards and the air duct widens upwards. All seven slice without support and without warnings.

| Project | Print time | Filament |
|---|---|---|
| `FrontHolder.3mf` | about 2.7 h | about 126 g |
| `MiddleHolder.3mf` | about 2.8 h | about 128 g |
| `BackHolder.3mf` | about 3.1 h | about 141 g |
| `RearPlate.3mf` | about 3.1 h | about 149 g |
| `FanAdapterFront.3mf` | about 1.7 h | about 74 g |
| `FanAdapterMiddle.3mf` | about 1.5 h | about 63 g |
| `FanAdapterBack.3mf` | about 1.7 h | about 74 g |

The times and weights are slicer estimates with PLA Basic.

### Rebuilding the print projects

1. In SolidCraft, export each body as binary STL to `build/<Part>.stl` with `lay_on_print_faces: true` (`file.export_stl`). The print faces are not kept in the saved design, so mark them first with `body.print_face` on the rear face, in the left frame: `FrontHolder` at (2.5, `FrontHolderDepth`, `HolderHeight` / 2), `MiddleHolder` at (2.5, `MiddleHolderY + MiddleHolderDepth`, `HolderHeight` / 2), `BackHolder` at (2.5, `BackHolderY + BackHolderDepth`, `HolderHeight` / 2), `RearPlate` on the outer face of its back wall at (2.5, `RearPlateY + RearPlateDepth`, `HolderHeight` / 2); with the defaults these are Y = 35, 164, 293 and 422 mm at Z = 64.75 mm. The fan adapters lie on their top face: `FanAdapterFront` at (2, 2, 0), `FanAdapterMiddle` at (2, `AdapterSplitFront` + 2, 0), `FanAdapterBack` at (2, `AdapterSplitBack` + 2, 0). The point goes in the field `point`; a call without it clears the print face. Export `RearPlate` with `quality: "fine"` for the threads.
2. Run `python tools/make_bambu_projects.py`. It centres each part on the plate, has the Bambu Studio command line write `export/<Part>.3mf` with 3 walls, then finds the Ø 5.4 mm insert holes in the mesh and adds the reinforcing modifiers to the project. It stops if a part has not the expected number of insert holes (`INSERT_HOLES` in the script); update that table when the design gets more or fewer inserts. It needs Bambu Studio in `C:\Program Files\Bambu Studio` (or the folder in `BAMBU_STUDIO`); it merges the system profiles' `inherits` chains first, because the command line does not.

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

The repository contains no third-party files; the upstream project whose dimensions it uses is credited above.
