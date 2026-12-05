# CLAUDE.md

## Routine

After a **significant change** — one that makes something in this file wrong or incomplete (files added/renamed/reorganized, a new convention adopted, git/LFS setup changed) — say which section is affected and ask:

> Would you like to modify `CLAUDE.md` accordingly?

Do not ask on turns that change nothing here (questions, inspection, small edits that fit existing conventions). Keep this file lean — only what's needed to understand the repo.

## Repository nature

A 3D-printable organizer for the centre armrest bin of the **Kia Sorento 2026, India spec** (4th gen MQ4 facelift, right-hand drive). Several alternative designs live side by side, one folder each. Parametric CAD in build123d, run with the text-to-cad `cad` tool (`cad run src/<design>/<script>.py`; checks via `cad model inspect|interference|dfm|snapshot`). No other build system, no tests. Do not invent build/lint/test commands. One exception: `WirelessCharger/` is a separate part with no CAD source, only meshes, edited by Python scripts (see Layout).

The bin's interior dimensions are **not published anywhere**. They come from five iPhone scans of the bin made on 2026-11-29:

- **TrueDepth** (`ArmRestScan_4/`): gives the shape.
- **LiDAR fused meshes** (`ArmRestScan_5/` at 5 mm, `ArmRestScan_2/` at 11 mm).
- **LiDAR raw depth frames** (`ArmRestScan_3/`, `ArmRestScan_1/`).

Each length and width is the median of the scans that measure it reliably. Four agree within about 2 mm; `ArmRestScan_3` reads 2–4 mm long and is outvoted.

- **Numbers to design to:** section 5 ("Measured") of `docs/measurements.md`, about ±2 mm. Not the aftermarket bounds in its section 3.
- **Geometry to design against:** `src/reference_bin_cavity/` models the same numbers.
- **Key sizes:** the throat (the narrowest opening, 175 mm above the felt) is 245 × 182–189 mm. The rim is 194 mm deep, with a ≈ 15 mm rounded edge flaring out to 262 × 195–200 mm. The rear wall leans out 17.2°, corners are ≈ 3 mm, and the lid hinges at the rear.
- **How the designs fit** (`docs/measurements.md` section 9): no flange on the deck. Each design is a tub whose walls lean like the bin's (`front_draft` 5°, `rear_draft` 17°, `side_draft` 2°), sized by `bin_geometry.fit_box` to stay `fit_clearance` (1.5 mm) inside the scan from its floor to the throat. Above the throat, a 45° collar is cut to the rounded rim edge, and the part hangs on that edge. `top_above_rim` sets its top: −1 for c1 and c3; +3 for c2, so its upper tray swings clear. The collar is trimmed at the rear to `bed_size` − 1 (255 mm). Print a design's `fit_test_ring` (collar and throat band) before a full part; correct the scan table, not the designs.

Model frame (all designs): mm, +Z up, lowest floor on Z = 0 (each printed part is modelled as it prints); −X = front of the car (latch notch), +Y = the car's right = driver's side in RHD. XY = 0 on the bin's throat centre (as in the cavity model); a part's underside is `Z_BASE` above the felt. `mirror_for_rhd` (0 = LHD) mirrors each design's asymmetric layout across the car's centre line. c2 and c3 do this by building against the mirrored bin and mirroring the finished parts, so the shell still fits the real bin. c1 mirrors only its layout.

## Layout

One folder per design under `src/`, numbered `concept_<n>_<name>` as successive iterations, mirrored by the same name under `exports/`:

- `src/concept_1_drop_in_tray/sorento_armrest_organizer.py` — concept 1, one-piece drop-in tray (255 × 195 × 71 mm, layout after `Sorento_Arm_Rest_*.jpg`; its wall reliefs are off, `side_reliefs = 0`). Models: `fit_test_ring`, `armrest_tray` (PETG/ASA/ABS), `tpu_liner_mats` (TPU 95A), `sorento_organizer_assembly`.
- `src/concept_2_cantilever/` — concept 2, two-tier organizer after `Concept_Design_2.png`: a drafted lower tub and an upper tray (the lower tub's outline at its top) that swings 45° on a corner M5 pivot (heat-set insert in a lower-tub boss, printed flanged bushing). `design_brief.md` is the original prompt; `sorento_cantilever_organizer.py` holds the models `fit_test_ring`, `lower_console_tray`, `swing_out_upper_tray`, `pivot_bushing` (nylon/POM/PETG), `cantilever_assembly_closed`, `cantilever_assembly_open` (assemblies also show the M5 screw and insert).
- `src/concept_3_bento/sorento_bento_caddy_organizer.py` — concept 3, bento caddy after `Concept_Design_3.png`: an outer drop-in frame (255 × 196 × 65 mm, two bays split by a 5 mm saddle) holding two removable sub-caddies that hang on a 45° lip seat. The caddies are not interchangeable: their outer walls lean like the frame's (front caddy 5° at the front, rear caddy 17° at the rear), and the walls facing the saddle lean `caddy_draft`. Each has a fold-flat handle on inward pins (or a fixed arch, `folding_handle = 0`). Models: `fit_test_ring`, `outer_dropin_frame`, `sub_caddy_left`, `sub_caddy_right` (ABS/PETG), `folding_handle`, `tpu_liners` (TPU), `bento_assembly` (poses `folded`, `upright`), `bento_exploded_view`.
- `src/reference_bin_cavity/bin_geometry.py` — plain module (no models, no params): the scanned section table, `cavity_loft`, `DraftedBox` (a rounded tub with a draft per wall) and `fit_box`. The cavity model, the gauges and all three designs import it; the designs add its folder to `sys.path`. Correcting the table resizes all of them.
- `src/reference_bin_cavity/sorento_armrest_bin_cavity.py` — not a design: a reference model of the car's bin, in the designs' frame. Z = 0 is on the felt and XY is centred on the throat. It is a ruled loft through the scanned sections (from `bin_geometry.py`): TrueDepth shape, with each row moved to the five-scan median length and width. Models: `bin_cavity` (the bin's air volume), `bin_shell` (walls plus a flat deck at the rim; their thickness is not measured), `max_insert_envelope` (the cavity shrunk by `fit_clearance`), `bin_cavity_assembly`. To check a design, put it in an assembly with `bin_shell` and run `cad model interference`.
- `src/reference_bin_cavity/cavity_test_gauges.py` — printable gauges that check the cavity model in the car (imports the cavity script as a sibling module). Each is an 8 mm band of the cavity at a measured height, as a ribbed ring printed flat; it should rest level at its labelled height. Models: `cavity_gauge_z25`, `cavity_gauge_z105`, `cavity_gauge_z145`, `cavity_gauge_z175` (PETG), `cavity_gauges_in_bin`. Test and reading guide: `docs/measurements.md` section 8.
- `exports/<design>/` — STEP/STL/3MF of the printed parts, and GLB of the assemblies for viewing (`sorento_organizer_assembly`, `cantilever_assembly_closed|open`, `bento_assembly`, `bento_exploded_view`), written by `cad model export`; regenerable from the script. `exports/reference_bin_cavity/` holds STEP/STL of the bin models, STEP/STL/3MF of the four `cavity_gauge_z*`, and GLBs of `bin_cavity_assembly` and `cavity_gauges_in_bin`.
- `docs/measurements.md` — research notes:
  - car identity and bin layout;
  - size bounds from aftermarket listings, kept to record where 288 × 211 mm came from;
  - the measure-in-car checklist;
  - a "Measured" table of scan values, mapping each checklist item to the `model.param` it sets (section 5);
  - how the five scans were processed and how well they agree (section 6);
  - the cavity model (section 7);
  - the cavity-gauge test print: procedure and how to read the results (section 8);
  - how the designs are sized to the scan, and the layout changes that forced (section 9).
- `ArmRestScan_1/` … `ArmRestScan_5/` — raw scans of the empty bin with the lid open, from the iPhone app "3D Scanner App". All are in ARKit world frame, +Y up.
  - `ArmRestScan_1/<timestamp>/` and `ArmRestScan_3/<timestamp>/` (raw LiDAR): 605 / 1298 depth maps (`depth_*.png`, 256 × 192, uint16 mm), with `conf_*.png` (confidence 0–2; use 2) and `frame_*.json` ARKit poses. The poses drift (±3–6 / ±5–11 mm), so measure within single frames, never from the combined cloud.
    - Widths are unreliable: seen edge-on, the near side wall smears outward. Use scan 3's below ≈ 85 mm only; scan 1 almost never sees both side walls.
    - Not usable: scan 1's `export.obj` (≈ 1,000 vertices) and empty `measurements.json`, and scan 3's `points.ply` (a 9k-point preview).
  - `ArmRestScan_2/<timestamp>/` (LiDAR): `export_refined.obj`, a fused mesh with 11 mm resolution. Sample it densely (≈ 1 point per mm²) before measuring in thin height bands.
  - `ArmRestScan_4/<timestamp>/` (TrueDepth): 627 depth maps (`depth_*.exr`, 640 × 360) and `frame_*.jpg` + `calib_*.json`; `optimized_poses/` holds poses for 75 of the frames. Measure from those depth frames, not from its `export_refined.obj`, which has doubled ghost walls and makes the bin ≈ 10 mm too long.
  - `ArmRestScan_5/<timestamp>/` (LiDAR): `export_refined.obj`, a fused mesh with 5 mm resolution that rounds corners to ≈ 10 mm. It also holds 159 frames (`frame_*.jpg` + `.json` poses), a textured mesh and `world_map.arkit`.
  - Both meshes smooth the rounded rim edge into the walls: do not use their widths above ≈ 170 mm (the 11 mm mesh reads up to 13 mm too wide there).
- `docs/references/Concept_Design_*.png` — blueprints for concepts 2 and 3, numbered to match their concept (there is no `Concept_Design_1.png`); their printed numbers are illustrative, not dimensions.
- `docs/references/Sorento_Arm_Rest_*.jpg` — aftermarket listing photos concept 1 (drop-in tray) is modelled after.
- `WirelessCharger/` — a separate part: a wireless-charger organizer for the bin, mesh only, edited with trimesh and manifold3d (`python <script>.py`, not `cad run`). Frame: mm, +Z up, underside on Z = 0; −Y = front (sloped front wall, cable recess), −X = the side with the tilted wall strip, which faces the wider gap in the bin. It is 71 × 133.13 × 63: X 0–68 at the floor, out to −3 at the tilted strip. Walls 1.2 mm, floor 2.5 mm.
  - `WirelessChargerOrganizer_wall1.2mm.stl` — the current part, written by `modify_organizer.py`; regenerate it rather than editing it.
  - `modify_organizer.py` — builds it from the tilted backup. It fills the floor lettering, then makes three changes, each a setting at the top: +3 mm on the −X side (`LEFT`), +7 mm just in front of the rear wall (`LONG`), and −5 mm height by scaling Z above z 26, so the front wall and cable recess keep their height (`LOW`). The widening and lengthening move every vertex beyond a plane, and refuse a plane that a face crosses at an angle.
  - Backups, the only sources (there is no CAD):
    - `.printed-backup.stl` — the part as printed, with a vertical −X wall, 65 × 126.13 × 68.
    - `.tilted-backup.stl` — 1.2 mm walls and the tilted strip, lettering still in the floor.
    - `.branded-backup.stl` — a vertical wall, with the lettering.
  - `thin_walls.py` — the earlier wall-thinning step (reads the printed backup).
  - `dimension_viewer/` — `index.html` and `mesh.json`, published as the artifact "Charger Organizer Dimensions". Each change is coloured, and the printed part is drawn as an outline. `make_mesh_json.py` writes `mesh.json` and prints the measurements behind the table. After changing the STL: rerun it, update the `DIMS` table in `index.html` by hand, and republish both files.
- `tmp/` — git-ignored scratch: check scripts and snapshots. `tmp/fit_check.py` (`cad run tmp/fit_check.py c1 c2 c3`) seats each design's parts in the scanned bin and prints their overlap with its walls.

## Git

- Git LFS installed locally; `.gitattributes` routes `*.stl`, `*.3mf`, `*.pdf`, `*.step`, `*.glb` to LFS (STEP too, though text: `exports/concept_3_bento/tpu_liners.step` is ~19 MB and every re-export would add another copy to history). `*.png` and `*.jpg` are deliberately **not** routed (small doc images are cheaper as plain blobs). Add any new binary extension to `.gitattributes` **before** its first commit. None of the scan data (≈ 830 MB, untracked) is routed yet: `.exr` (627 files), `.arkit`, and the 3806 depth/confidence `.png` files of `ArmRestScan_1` and `_3`. The `*.png` exclusion means those would go in as plain blobs. Route them (e.g. a path rule like `ArmRestScan_*/** filter=lfs …`), or ignore them, before committing `ArmRestScan_*`.
- `.gitignore` ignores `/tmp/`, `__pycache__/` and `/.codex/` (local Codex config, not part of the project).
