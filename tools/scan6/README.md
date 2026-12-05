Scan 6 analysis (docs/measurements.md section 10). Run from this folder, in order, with
`uv run --no-project --with numpy --with scipy --with matplotlib --with pillow --with pillow-heif python -I <script>`:

1. `heic2jpg.py <scan dir> s6jpg` - photos to small JPEGs (make `s6jpg/` first).
2. `s6_load.py <scan dir>/textured_output.obj s6_raw.npz` - surface sample of the mesh.
3. `s6_view.py s6_raw.npz s6_al.npz plan.png side.png` - level on the felt, square in plan.
4. `s6_prof.py`, `s6_feat.py`, `s6_strip.py` - wall profiles, scale cues, strip extent.
5. `s6_ruler.py`, `s6_ticks.py`, `s6_probe.py` - model-frame rulers and fin-plane probes
   projected into the photos through poses.json (scale 1.10, crest = 194, X on the front wall).
