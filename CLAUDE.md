# CLAUDE.md

## Routine

After a **significant change** — one that makes something in this file wrong or incomplete (files added/renamed/reorganized, a new convention adopted, git/LFS setup changed) — say which section is affected and ask:

> Would you like to modify `CLAUDE.md` accordingly?

Do not ask on turns that change nothing here (questions, inspection, small edits that fit existing conventions). Keep this file lean — only what's needed to understand the repo.

## Repository nature

A 3D-printable organizer for the centre armrest bin of the **Kia Sorento 2026, India spec** (4th gen MQ4 facelift, right-hand drive). Several alternative designs live side by side, one folder each. Parametric CAD in build123d, run with the text-to-cad `cad` tool (`cad run src/<design>/<script>.py`; checks via `cad model inspect|interference|dfm|snapshot`). No other build system, no tests. Do not invent build/lint/test commands.

The bin's interior dimensions are **not published anywhere**. The outer lip size every design uses (288 × 211 mm) comes from an aftermarket tray listing, not from the car; print a design's `fit_test_ring` and tune its `model.param` values before trusting it. Do not take numbers from the estimated bounds in `docs/measurements.md`; once its section 5 "Measured" table holds car measurements, those are the numbers to design to.

Model frame (all designs): mm, +Z up, lowest floor on Z = 0 (each printed part is modelled as it prints); −X = front of the car (latch notch), +Y = the car's right = driver's side in RHD. `mirror_for_rhd` (0 = LHD) mirrors each design's asymmetric layout across the car's centre line.

## Layout

One folder per design under `src/`, numbered `concept_<n>_<name>` as successive iterations, mirrored by the same name under `exports/`:

- `src/concept_1_drop_in_tray/sorento_armrest_organizer.py` — concept 1, one-piece drop-in tray (288 × 211 × 71 mm, after `Sorento_Arm_Rest_*.jpg`). Models: `fit_test_ring`, `armrest_tray` (PETG/ASA/ABS), `tpu_liner_mats` (TPU 95A), `sorento_organizer_assembly`.
- `src/concept_2_cantilever/` — concept 2, two-tier organizer after `Concept_Design_2.png`: a drafted lower tub and an upper tray that swings 45° on a corner M5 pivot (heat-set insert in a lower-tub boss, printed flanged bushing). `design_brief.md` is the original prompt; `sorento_cantilever_organizer.py` holds the models `fit_test_ring`, `lower_console_tray`, `swing_out_upper_tray`, `pivot_bushing` (nylon/POM/PETG), `cantilever_assembly_closed`, `cantilever_assembly_open` (assemblies also show the M5 screw and insert).
- `src/concept_3_bento/sorento_bento_caddy_organizer.py` — concept 3, bento caddy after `Concept_Design_3.png`: an outer drop-in frame (288 × 211 × 65 mm, two bays split by a 5 mm saddle) holding two removable sub-caddies that hang on a 45° lip seat, each with a fold-flat handle on inward pins (or a fixed arch, `folding_handle = 0`). Models: `fit_test_ring`, `outer_dropin_frame`, `sub_caddy_left`, `sub_caddy_right` (ABS/PETG), `folding_handle`, `tpu_liners` (TPU), `bento_assembly` (poses `folded`, `upright`), `bento_exploded_view`.
- `exports/<design>/` — STEP/STL/3MF of the printed parts, and GLB of the assemblies for viewing (`sorento_organizer_assembly`, `cantilever_assembly_closed|open`, `bento_assembly`, `bento_exploded_view`), written by `cad model export`; regenerable from the script.
- `docs/measurements.md` — research notes: car identity, bin layout (factory upper tray on side ledges), unverified size bounds from aftermarket listings (including the 288 × 211 mm tray listing and how it conflicts with them), the measure-in-car checklist, and a "Measured" table mapping each checklist item to the `model.param` it sets.
- `docs/references/Concept_Design_*.png` — blueprints for concepts 2 and 3, numbered to match their concept (there is no `Concept_Design_1.png`); their printed numbers are illustrative, not dimensions.
- `docs/references/Sorento_Arm_Rest_*.jpg` — aftermarket listing photos concept 1 (drop-in tray) is modelled after.
- `tmp/` — git-ignored scratch: check scripts and snapshots.

## Git

- Git LFS installed locally; `.gitattributes` routes `*.stl`, `*.3mf`, `*.pdf`, `*.step`, `*.glb` to LFS (STEP too, though text: `exports/concept_3_bento/tpu_liners.step` is ~19 MB and every re-export would add another copy to history). `*.png` and `*.jpg` are deliberately **not** routed (small doc images are cheaper as plain blobs). Add any new binary extension to `.gitattributes` **before** its first commit.
- `.gitignore` ignores `/tmp/`, `__pycache__/` and `/.codex/` (local Codex config, not part of the project).
