# Creality scan analysis (2026-12-05)

Scripts behind `docs/measurements.md` section 11. Input: `OriginalScan/B3D LABS.zip`, extracted in
place (`OriginalScan/B3D LABS/B3D LABS/Mesh_20261205190306/`). Plain `python` (numpy, trimesh,
matplotlib), run from the repo root as `python tools/creality/<script>.py`; outputs (`.npz`, `.npy`,
`.png`, crops) land in the git-ignored `tmp/creality/` (`OUT` in `c_load.py`). Run in this order:

1. `c_formats.py` — the four exports (OBJ, PLY, STL, ASC) hold the same mesh; mesh statistics.
2. `c_views.py` — dominant surface normals, raw views.
3. `c_align.py` — floor plane and wall normals, drafts (`align0.npz`).
4. `c_frame.py` — rotate into the model frame (+X rear, +Y right, +Z up), floor on Z = 0 (`aligned.npz`).
5. `c_slice.py` — per-mm sections, first wall table (`slices.npy`).
6. `c_crest.py` — rim crest heights; the 0.38 deg roll that equalises both side drafts and crests.
7. `c_final.py` — apply the roll, centre on the throat (`final.npz`); then rebuild `dense.npy`
   (vertices + face centres + edge midpoints) with the snippet in the session, or rerun `c_grid.py`,
   which writes it.
8. `c_grid.py`, `c_rim.py`, `c_walls.py`, `c_strip.py`, `c_strip_num.py` — wall positions near the
   rim, cross-sections, unrolled wall maps, the slotted strips (`stripmaps.npy`).
9. `c_table.py` — the section table pasted into `bin_geometry.py` (`table.npy`).
10. `c_corners.py`, `c_corners2.py` — plan corner radii, floor fillet, floor map.
11. `c_validate.py [model.stl]` — signed distance of scan points to a built model
    (`cad model export <bin_cavity id> tmp/creality/new_bin_cavity.stl --tolerance 0.05` first).

`raw_to_model.txt` is the 4 x 4 transform from the raw scan coordinates to the model frame.
12. Strip detail (tabs and slots), after `c_final.py`/`dense.npy`: `s_crop.py` (strip_left/right.stl crops,
    for `cad stl snapshot`), `s_prof.py X,X,.. out.png` (Y-Z sections), `s_top.py` (top-surface height map),
    `s_meas.py` (per-X pad face and Z 191/192 crossings -> `strip_meas.npy`), `s_prof2.py`, `s_fin.py`
    (median profiles per feature, fins), `s_fit.py` (the `STRIP_*` constants), and
    `s_validate_strips.py <cavity.stl> [...]` (scan vs model by strip feature).
