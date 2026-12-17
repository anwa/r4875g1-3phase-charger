# Project Rules

## Inherited Rules

This project lives in the CAD family. Apply `../AGENTS.md` (SolidCraft toolchain, modelling workflow, project layout) and `../../AGENTS.md` (global rules: language, Git authority, commit format, versioning principles, documentation style, evidence) in addition to the rules below. This file contains only what is specific to this project and takes precedence over the inherited files.

If the inherited files are not present: write all repository content in English, never commit secrets, and never push, tag or publish without the user's approval.

## Project

Mechanical mount for three Huawei R4875G1 rectifier modules standing side by side in the 3-phase charger: a front, a middle and a back holder, a rear plate with the cable gland threads, three fan adapters below and a recess for a perforated sheet on top.

- `r4875g1-3phase-charger.sc` is the design and the single source of the geometry. `README.md` lists its parameters; keep both in step.
- The reference material the model was rebuilt from is no longer in the repository: the FreeCAD design `3xR48xx_Gehäuse.FCStd` and the upstream project https://github.com/patagonaa/huawei-r48xx by Patrick (MIT License; `psu.scad` holds the rectifier dimensions, `psu-case.scad` the original single-module holders). The FreeCAD design remains in the Git history before the commit that removed it; the upstream project is only on GitHub. Keep the credit to the upstream project in the README.

## Model Conventions

- X runs across the modules, Y is the insertion direction (the front face of the front holder is Y = 0, the modules slide in towards +Y), Z is up.
- Every part is one body: `FrontHolder`, `MiddleHolder`, `BackHolder`, `RearPlate`, `FanAdapterFront`, `FanAdapterMiddle`, `FanAdapterBack`. Its features carry the part's name (the holder name, `RearPlate` or the adapter name) as prefix; the sheet recess `SheetRecess` cuts all four upper parts in one feature.
- Z positions inside the parts start at `FrameBottom`, X positions at `FrameWidth`; never use `FrameWidth` for a height.
- All four parts keep the same gap `HolderGap`; the rear plate follows the back holder through `RearPlateY`.
- Openings are built once and repeated with a rectangular pattern over `PsuCount` at `PsuPitch`.
- The entry chamfers pick their edges by point; they cover the three openings of the current design. When `PsuCount` changes, re-pick the chamfer edges.

## Version

- The single version source is `VERSION` (`x.y.z`, without `v`).

## Checks

Before every commit that changes the design:

- `measure` every body and compare the volumes with the values in `README.md`; update the table with a deliberate change.
- Try changed parameters on a checkpoint (`edit.checkpoint`, `parameters.change`, `edit.restore_checkpoint`): no feature may fail.
- Re-export `export/r4875g1-3phase-charger.step` from the saved design.
- Rebuild the Bambu Studio projects `export/<Part>.3mf` for the user's Bambu Lab P1S as the README describes: print-face STLs in `build/` (ignored), then `tools/make_bambu_projects.py`. Never write them with a plain SolidCraft 3MF export.
