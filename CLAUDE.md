# CLAUDE.md

## Routine

After a **significant change** — one that makes something in this file wrong or incomplete (files added/renamed/reorganized, a new convention adopted, git/LFS setup changed) — say which section is affected and ask:

> Would you like to modify `CLAUDE.md` accordingly?

Do not ask on turns that change nothing here (questions, inspection, small edits that fit existing conventions). Keep this file lean — only what's needed to understand the repo.

## Repository nature

3D-printable organizers for the centre armrest bin of the **Kia Sorento 2026, India spec** (4th gen MQ4 facelift, right-hand drive), two kinds, one top-level folder each:

- `ArmRest/` — organizers that fill the bin. Several alternative designs live side by side, one folder each. Parametric CAD in build123d, run with the text-to-cad `cad` tool from inside `ArmRest/` (`cad run src/<design>/<script>.py`; checks via `cad model inspect|interference|dfm|snapshot`).
- `WirelessCharger/` — a wireless-charger organizer for the bin, with no CAD source, only meshes, edited by Python scripts (see Layout).

No other build system, no tests. Do not invent build/lint/test commands. Paths in this file that do not start with `WirelessCharger/` are relative to `ArmRest/`, except in the Git section; only `CLAUDE.md`, `.gitattributes` and `.gitignore` sit at the root.

The bin's interior dimensions are **not published anywhere**. Since 2026-12-05 they come from a **Creality structured-light scan** (`OriginalScan/`, `docs/measurements.md` section 11): a 0.6 mm mesh with metric scale, its walls within 0.1–0.4 mm of straight lines. It replaced the earlier sources, whose raw data (`ArmRestScan_1/` … `_6/`) was deleted on 2026-12-06; their findings stay in `docs/measurements.md`:

- **Five iPhone scans (2026-11-29):** TrueDepth scan 4, LiDAR meshes 5 and 2, raw LiDAR 3 and 1 (section 6). Their median was 2–4 mm short; scan 3, outvoted as an outlier, had the lengths right.
- **A photogrammetry scan of the rim** (scan 6, 2026-11-30; section 10). It found the **slotted strips** along the rear half of each side wall, the factory sliding tray's mount, but read them as flush with the wall.

- **Numbers to design to:** section 5 ("Measured") of `docs/measurements.md` (*Creality* values, about ±0.5 mm). Not the aftermarket bounds in its section 3.
- **Geometry to design against:** `src/reference_bin_cavity/` models the same numbers.
- **Key sizes:**
  - The throat (175 mm above the felt, a reference height) is 246.7 × 185.4–192.3 mm. The floor is 178.5 × 175–181.
  - The side walls stand upright for the bottom ≈ 50 mm, then lean ≈ 3°; the front wall leans 5.7°, the rear 16.2°. Corners are 5–8 mm (model 6). The lid hinges at the rear.
  - **There is no rounded rim edge.** The walls run straight to ≈ 190, then curl over in a small bead. Its crest is the bin's top edge: one plane along the front lip (192.7) and side walls (rising to 197.8 at X 124), climbing at the rear corners to the step behind the rear ledge (201.5 at X 139). The section table stops at `RIM_Z` = 192.5, and the designs set their heights from it. The cavity model goes up to the crest.
  - **A shallow ledge** runs along the front and side walls, 7.85 mm under the crest and parallel to it (185.0 at the front wall, 187.5 at X 0). At it the wall steps out 0.5–0.8 mm; above it the wall stands upright. The rear wall has none.
  - The slotted strips are three pads standing **2.9–4.5 mm** into the bin (deeper toward the rear), from X 6 back to the rear wall. Their lower edges bevel from Z 177.6 to ≈ 187, and their tops are a flat shelf rising from 188.2 to 190.7. Two 5.5 mm gaps part them, and fins beside the gaps reach down to Z 176.5.
  - **Four tabs per side** stand on the shelf (X 12.7–35.2, 47.7–62.8, 73.9–88.8, 102.8–117.4; tops 192.45–194.15), each with a **≈ 1.8 mm slot** behind it down to the shelf. The factory tray hooks in there, and so can an organizer tray (hooks ≤ 1.2 mm thick). Table: `docs/measurements.md` section 11.
- **How the designs fit** (since 2026-12-06; `docs/measurements.md` section 9): no flange on the deck. This is c1–c3; c4's lower tray is the exception (see Layout): it stands on the felt, a `bg.FittedTub` (the scanned cavity 1.5 mm in, plan taper and all) from the felt to its top, well under the strips.
  - Each design is a tub whose walls lean like the bin's (`front_draft` 5°, `rear_draft` 17°, `side_draft` 2°), sized by `bin_geometry.fit_box` to stay `fit_clearance` (1.5 mm) inside the cavity from its floor to the throat.
  - It **rests on the bin's end walls**: four seat pads (`bg.seat_pads`, two per end wall, Z 160–175) whose faces are the scanned walls, `seat_gap` (0) off them. So it sits at its modelled height, ±1.2 mm for ±0.5 mm of scan error in length.
  - Along the rear half its side walls **step in past the strips** (`bg.strip_relief`), leaning like the tub and keeping their thickness, with a tapered, rounded front end.
  - Above the throat a 45° band is cut to the cavity carried straight up from a row under the curl (`bg.band_clip_z`). It only stiffens the rim.
  - `top_above_rim` sets the top relative to `RIM_Z`: +1.5 for c1 and c3; +5 for c2, so its upper tray swings 1.3 mm over the side-wall crest (asserted, `swing_clearance`).
  - Print a design's `fit_test_ring` (its top from 2 mm under the pads) before a full part; correct the scan table, not the designs.
- **Design status:** c1–c3 are built and exported to the Creality scan; c4 has its lower tray (with a folding carry handle) only (its upper tray is not modelled), plus five two-layer proposals awaiting a pick (`two_layer_concepts.py`). `tools/fit_check.py` finds no overlap with the walls, the strips or their path down; each c1–c3 tub rests on its pads, c4's on the felt. Every printed part passes the FDM check except the c3 TPU liners (hatch slivers, as before). Not measured: the clearance under the closed lid, and the deck beyond the crest (taken as no higher).

Model frame (all designs): mm, +Z up, lowest floor on Z = 0 (each printed part is modelled as it prints); −X = front of the car (latch notch), +Y = the car's right = driver's side in RHD. XY = 0 on the bin's throat centre (as in the cavity model); a part's underside is `Z_BASE` above the felt. `mirror_for_rhd` (0 = LHD) mirrors each design's asymmetric layout across the car's centre line. c2 and c3 do this by building against the mirrored bin and mirroring the finished parts, so the shell still fits the real bin. c1 mirrors only its layout. c4 has no such switch: `long_bay_on_right` picks its long bay's side.

## Layout

### `ArmRest/`

Run its scripts from inside `ArmRest/`: their paths are relative to it. One folder per design under `src/`, numbered `concept_<n>_<name>` as successive iterations, mirrored by the same name under `exports/`:

- `src/concept_1_drop_in_tray/sorento_armrest_organizer.py` — concept 1, one-piece drop-in tray (251.7 × 195.2 × 71 mm, layout after `Sorento_Arm_Rest_*.jpg`; its wall reliefs are off, `side_reliefs = 0`). Models: `fit_test_ring`, `armrest_tray` (PETG/ASA/ABS), `tpu_liner_mats` (TPU 95A), `sorento_organizer_assembly`.
- `src/concept_2_cantilever/` — concept 2, two-tier organizer after `Concept_Design_2.png`: a drafted lower tub and an upper tray (the lower tub's outline at its top, before the strip relief) that swings 45° on a corner M5 pivot (heat-set insert in a lower-tub boss, printed flanged bushing). `design_brief.md` is the original prompt; `sorento_cantilever_organizer.py` holds the models `fit_test_ring`, `lower_console_tray`, `swing_out_upper_tray`, `pivot_bushing` (nylon/POM/PETG), `cantilever_assembly_closed`, `cantilever_assembly_open` (assemblies also show the M5 screw and insert).
- `src/concept_3_bento/sorento_bento_caddy_organizer.py` — concept 3, bento caddy after `Concept_Design_3.png`: an outer drop-in frame (251.7 × 195.2 × 65 mm, two bays split by a 5 mm saddle) holding two removable sub-caddies that hang on a 45° lip seat. The caddies are not interchangeable: their outer walls lean like the frame's (front caddy 5° at the front, rear caddy 17° at the rear), the walls facing the saddle lean `caddy_draft`, and each lip recess keeps `RIM_MIN` (2.5 mm) of frame rim outside it, so the rear caddy, along the strip relief, is narrower (159.7 vs 173.2 mm). Each has a fold-flat handle on inward pins (or a fixed arch, `folding_handle = 0`). Models: `fit_test_ring`, `outer_dropin_frame`, `sub_caddy_left`, `sub_caddy_right` (ABS/PETG), `folding_handle`, `tpu_liners` (TPU), `bento_assembly` (poses `folded`, `upright`), `bento_exploded_view`.
- `src/concept_4_two_layer/sorento_two_layer_organizer.py` — concept 4, two-layer organizer after `InternalTray.avif`: a full-length lower tray standing on the felt, and above it, later, a half-length upper tray hanging from the strips' tabs along the rear half (not modelled yet).
  - The lower tray is a `bg.FittedTub`: the scanned cavity `fit_clearance` (1.5 mm) in, from `z_base` to its top, so its plan tapers like the bin's (wider at the front: 183.9 vs 174.0 mm across at the top) and each wall leans as the bin's does at that height (the sides upright below ≈ 50). 221.4 × 183.4 × 120 mm. Standing on the felt, nothing else locates it: the first print, a rectangular `fit_box` tub with 2° sides, stood 6–8 mm off each side wall at the front end. Its bottom edge is chamfered at 45°, `tray_height` 120. That leaves 56.5 mm under the strips' fins for the upper tray, whose depth is not decided.
  - Its inside is cut from one loft over its whole height (`inner_solid`): the bays' pockets and the cut over the dividers, lofted apart through the tub's several bands, left inside-out pieces.
  - Bays, with vertical dividers: a full-length long bay along one side (`long_bay_width` 60, `long_bay_on_right`; bay widths are taken at the cross divider, and the bays along the side walls widen toward the front), the rest split across at `front_bay_length` (86, which puts the cross divider under the tray's centre of mass) into a rear bay and two front bays side by side (`front_split`).
  - It is cut from the solid tub, not fused shell + dividers (that fuse fails); the divider tops stay square (OCCT rounds only 4 of 20 edges). No `fit_test_ring`.
  - Folding carry handle (2026-12-06): c3's U-handle, same dimensions, its pins snapping into two trunnion posts on the cross divider; the pivot runs across the car within 0.4 mm (along) and 3 mm (across) of the tray's centre of mass, so the tray lifts level. One post sits at the long divider's junction, its face flush with it (`HANDLE_Y`). It turns 180°: folded over the rear bay (0, 3 mm under the rim), upright (90), folded over the front bays (180, 8 mm under: the pivot is off-centre in the handle's thickness). Notches in the long divider and the front split under the folded grip are its rests; the cross divider is notched under the legs for the tip's sweep.
  - Models: `lower_tray` (PETG), `folding_handle` (PETG, printed flat), `lower_tray_with_handle` (poses `folded_rear`, `upright`, `folded_front`; sequence `fold`, in its GLB), `two_layer_assembly` (the lower tray, handle folded rearward, so far).
- `src/concept_4_two_layer/two_layer_concepts.py` — five two-layer proposals (2026-12-06), not designs: plain 2 mm slab dividers, no print check. Each pairs a lower tray on the felt with a half-length upper tray hung from the strips (rim at 194 on `ledge_block` with `strip_tab_notches`, front wall at X 2, side walls stepped in by `strip_relief`). A photo layout, B stepped tower, C grid + phone dock, D carry caddy, E cup carrier. Models: `concept_<a-e>_in_bin` (in the half `bin_shell`; interference-clean against it) and `concept_<a-e>_exploded`. The renders are on the claude.ai artifact "Two-layer armrest concepts"; none is exported.
- `src/concept_4_two_layer/stacked_concepts.py` — not a design: c4's lower tray with each of c1–c3 above it as the upper layer, unchanged (each already sits clear of the tray's top: gaps 3, 31, 9 mm; asserted ≥ 1). Each model holds the half `bin_shell`, the lower layer (`lower_layer`: the tray, drawn lighter, and its handle folded rearward) and the design's assembly (c2 closed), seated, plus a 10 s GLB-only animation `install`: the empty bin, the lower tray dropping in with its handle upright, the handle folding down, then the upper design. Models: `install_c1`, `install_c2`, `install_c3`.
- `src/reference_bin_cavity/bin_geometry.py` — plain module (no models, no params). It holds:
  - `SCANNED_SECTIONS`: the Creality section table, 15 heights from 0 to `RIM_Z` (192.5), already centred on the throat (`XM` = 0, side walls at ±70).
  - `SECTIONS`: the same rows made exactly symmetric about the throat's centre line. The bin is a symmetric trapezoid; the scan's rows were within 0.5 mm of it.
  - `cavity_loft`, `DraftedBox` (a rounded tub with a draft per wall) and `fit_box` (c1–c3); `FittedTub` (a tub following the section table `clearance` in, no section wider than any row above it, its outlines counter-clockwise; c4's lower tray).
  - For seating a design: `seat_pads` (`SEAT_BAND`), `strip_relief` (`STRIP_LINE`, `strip_line_d`; `wall=` gives a wall's inside) and `band_clip_z`.
  - For the reference model only, the features the table leaves out:
    - the rim crest: `CREST_LINE`, `CREST_REAR`, `crest_z(x)`, `under_crest()`, which cuts a solid's top to the crest;
    - the rear ledge: `LEDGE_*`, and `rim_rows()` (the sections above `RIM_Z`);
    - the wall step: `STEP_LINE`, `step_z(x)`, `lower_rows()`, `upper_rows()`, `under_step()`.

  The cavity model, the gauges and all the designs import it; the designs add its folder to `sys.path`. Correcting the table resizes all of them. The slotted strips are separate: `STRIP_*` constants, `slot_strips(grow, mirror)` (pads, bevels, gaps, fins, tabs and the upper wall behind the tabs' slots, as solids to cut from a cavity), `strip_shelf_z(x)`, `strip_wall_d(x)` and `strip_y(d, x, side)` (to place a part against the tabs and slots; `d` is depth into the bin from the side wall's line at the throat) and `strip_envelope(clearance, z0, z1, mirror)` (their upright envelope, for a part that must pass them going down). `cavity_loft` leaves them out, and the crest and the step too; the designs keep clear of the strips through `strip_relief`.
- `src/reference_bin_cavity/sorento_armrest_bin_cavity.py` — not a design: a reference model of the car's bin, in the designs' frame. Z = 0 is on the felt and XY is centred on the throat. It is built from the Creality sections (from `bin_geometry.py`), with 6 mm corners. `cavity_body` joins two ruled lofts at the wall step, the lower walls and the upper walls, so the step stays sharp. Above `RIM_Z` the walls rise straight up to the rim crest, and at the rear the cavity reaches back over the ledge to the step. The built cavity sits a median of 0.02 mm from the scan on its walls (20–192 mm), 90% of points within 0.68 mm. Models: `bin_cavity` (the bin's air volume), `bin_shell` (walls plus a deck whose top follows the crest; their thickness is not measured), `max_insert_envelope` (the cavity shrunk by `fit_clearance`), `bin_cavity_assembly`. All three go up to the crest, carry the wall step, and include the slotted strips with the tabs whole. `check_crest`, `check_step` and `check_strips` assert those features. `cavity_solid`, which the gauges use, has no strips. To check a design, put it in an assembly with `bin_shell` and run `cad model interference`.
- `src/reference_bin_cavity/cavity_test_gauges.py` — printable gauges that check the cavity model in the car (imports the cavity script as a sibling module). Each is an 8 mm band of the cavity at a measured height, as a ribbed ring printed flat; it should rest level at its labelled height. Models: `cavity_gauge_z25`, `cavity_gauge_z105`, `cavity_gauge_z145`, `cavity_gauge_z175` (PETG), `cavity_gauges_in_bin`. Z175's band reaches the strips, so its side walls step in along the rear half to pass them (`STRIP_RELIEF`). Rings printed before 2026-12-05 came from the iPhone model. Test and reading guide: `docs/measurements.md` section 8.
- `src/reference_bin_cavity/designs_in_bin.py` — not a design: for viewing the fit. Each model puts one design's assembly (c2 closed) at `Z_BASE` in `bin_shell` cut along the car's centre line, so the seat pads and, on the +Y side wall, the strips beside the strip relief show. Models: `c1_in_bin`, `c2_in_bin`, `c3_in_bin`, `c4_in_bin`, and `designs_in_bin` (c1–c3 side by side along +Y, 300 mm apart).
- `exports/<design>/` — STEP/STL/3MF of the printed parts, and GLB of the assemblies for viewing (`sorento_organizer_assembly`, `cantilever_assembly_closed|open`, `bento_assembly`, `bento_exploded_view`, `two_layer_assembly`, and the animated `lower_tray_with_handle` and `install_c1|c2|c3`), written by `cad model export`; regenerable from the script. `exports/reference_bin_cavity/` holds STEP/STL of the bin models, STEP/STL/3MF of the four `cavity_gauge_z*`, and GLBs of `bin_cavity_assembly`, `cavity_gauges_in_bin`, `designs_in_bin` and `c4_in_bin`.
- `docs/measurements.md` — research notes:
  - car identity and bin layout;
  - size bounds from aftermarket listings, kept to record where 288 × 211 mm came from;
  - the measure-in-car checklist;
  - a "Measured" table of scan values, mapping each checklist item to the `model.param` it sets (section 5);
  - how the five scans were processed and how well they agree (section 6);
  - the cavity model (section 7);
  - the cavity-gauge test print: procedure and how to read the results (section 8);
  - how the designs are sized to the scan, and the layout changes that forced (section 9);
  - scan 6 and the slotted strips: method, findings, effect on the designs (section 10);
  - the Creality scan: files, frame and transform, method, comparison with the iPhone model, findings (section 11).
- `OriginalScan/` — the Creality scan (2026-12-05), the source of the model.
  - `B3D LABS.zip` is the original download. It holds the mesh exported four ways, identical (`.ply`, `.stl`, `.obj`, `.asc`), plus a `.mtl` with a flat colour (there is no texture).
  - Only `B3D LABS/B3D LABS/Mesh_20261205190306/Mesh_20261205190306.ply` is kept extracted: 492,777 vertices with normals, 987,182 triangles, mm. It is what `tools/creality` reads. Extract the zip in place to get the other formats back (only `c_formats.py` needs them).
  - The mesh is open (no hole filling): ≈ 10 mm holes at the positioning markers, the front wall only 46% covered, the front-left floor corner missing.
  - Five pentagonal blocks standing on the felt are scan aids, not the bin.
  - Its axes are arbitrary: the 4 × 4 transform to the model frame is in section 11 of `docs/measurements.md` (and `tools/creality/raw_to_model.txt`). It levels on the felt for pitch and on the side walls for roll; the felt is ≈ 0.3° off across.
- `docs/references/Concept_Design_*.png` — blueprints for concepts 2 and 3, numbered to match their concept (there is no `Concept_Design_1.png`); their printed numbers are illustrative, not dimensions.
- `docs/references/InternalTray.avif` — photo of an aftermarket lower tray in the bin (looking down, front at left), concept 4's reference; no dimensions.
- `docs/references/Sorento_Arm_Rest_*.jpg` — aftermarket listing photos concept 1 (drop-in tray) is modelled after.
- `tools/` — check and scan-analysis scripts (not models). `tools/fit_check.py` (`cad run tools/fit_check.py c1 c2 c3 c4`) seats each design's parts in the scanned bin and prints their overlap with its walls (the section table's, and the reference model's up to the crest), with the slotted strips and with their upright envelope (the way down), where the part bears 0.1 mm lower (its pads; for c4 the felt, "elsewhere"), and c2's swing margin over the crest, each with a planted fault. It imports each design inside a function, which the cad cache does not track: after a design edit it can replay a stale result; run `in_bin(...)` from a model of a new name to force a fresh one. Above `RIM_Z` its table-based "walls" are the cavity outline extended 40 mm up (the deck is unmeasured), so c2's open upper tray, swung out over the deck, reads as ≈ 54,000 mm³ in them; against the reference model it is clear. `tools/strip_check_fault.py`, `tools/crest_check_fault.py` and `tools/step_check_fault.py` are planted-fault tests of the cavity's strip, crest and step checks (`cad run`).
  - `tools/creality/` — the Creality analysis (plain `python` with numpy/trimesh, from `ArmRest/`; `README.md` gives the order). Paths are relative to `ArmRest/`; `OUT` in `c_load.py` sends every cache and image to `tmp/creality/`. `c_validate.py <stl>` measures a built model against the scan; the `s_*.py` scripts measured the strips' tabs and slots, and `s_validate_strips.py <stl>` checks a cavity against the scan feature by feature.
  - `tools/scan6/` — the scan-6 analysis, kept as a record: its input, `ArmRestScan_6/`, is deleted.
- `tmp/` — git-ignored scratch (snapshots, caches; `.gitignore` ignores a `tmp/` folder at any level); safe to delete at any time.

### `WirelessCharger/`

A separate part: a wireless-charger organizer for the bin, mesh only, edited with trimesh and manifold3d (`python <script>.py`, not `cad run`). Frame: mm, +Z up, underside on Z = 0; −Y = front (sloped front wall, cable recess), −X = the side with the tilted wall strip, which faces the wider gap in the bin. It is 71 × 133.13 × 63: X 0–68 at the floor, out to −3 at the tilted strip. Walls 1.2 mm, floor 2.5 mm.

- `WirelessChargerOrganizer_wall1.2mm.stl` — the current part, written by `modify_organizer.py`; regenerate it rather than editing it.
- `modify_organizer.py` — builds it from the tilted backup. It fills the floor lettering, then makes three changes, each a setting at the top: +3 mm on the −X side (`LEFT`), +7 mm just in front of the rear wall (`LONG`), and −5 mm height by scaling Z above z 26, so the front wall and cable recess keep their height (`LOW`). The widening and lengthening move every vertex beyond a plane, and refuse a plane that a face crosses at an angle.
- Backups, the only sources (there is no CAD):
  - `.printed-backup.stl` — the part as printed, with a vertical −X wall, 65 × 126.13 × 68.
  - `.tilted-backup.stl` — 1.2 mm walls and the tilted strip, lettering still in the floor.
  - `.branded-backup.stl` — a vertical wall, with the lettering.
- `thin_walls.py` — the earlier wall-thinning step (reads the printed backup).
- `dimension_viewer/` — `index.html` and `mesh.json`, published as the artifact "Charger Organizer Dimensions". Each change is coloured, and the printed part is drawn as an outline. `make_mesh_json.py` writes `mesh.json` and prints the measurements behind the table. After changing the STL: rerun it, update the `DIMS` table in `index.html` by hand, and republish both files.

## Git

- Work and commit directly on `main`; do not create feature branches (single-user repo, decided 2026-12-06).
- Git LFS installed locally; `.gitattributes` routes `*.stl`, `*.3mf`, `*.pdf`, `*.step`, `*.glb` and everything under `ArmRest/OriginalScan/` to LFS (STEP too, though text: `ArmRest/exports/concept_3_bento/tpu_liners.step` is ~19 MB and every re-export would add another copy to history). `*.png`, `*.jpg` and `*.avif` are deliberately **not** routed (small doc images are cheaper as plain blobs). Add any new binary extension to `.gitattributes` **before** its first commit. `ArmRest/OriginalScan/` is tracked through that path rule (committed 2026-12-06 as `OriginalScan/`, moved with the rule the same day): the 84 MB `B3D LABS.zip` and the 25 MB `.ply`, ≈ 105 MB of LFS storage, and of bandwidth on every fresh clone (free tier: 1 GB each). Do not add the zip's other formats.
- `.gitignore` ignores `tmp/` and `__pycache__/` at any level, and `/.codex/` (local Codex config, not part of the project).
