"""Per-X measurements of the strips from exact plane sections (final frame, |Y| outward).
u = |Y| - wall191(X) (negative = into the bin). Prints per 1 mm: pad face u (innermost, Z 184-188.5),
crossings at Z 191 and 192 (tab face, tab back, wall), slot floor Z, shelf Z."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
def wall191(x): return 96.18 - 0.02454 * x
def crossings(segs, z):
    out = []
    for p in segs:
        a, b = p[:-1], p[1:]
        k = (a[:, 1] - z) * (b[:, 1] - z) < 0
        t = (z - a[k, 1]) / (b[k, 1] - a[k, 1])
        out += list(a[k, 0] + t * (b[k, 0] - a[k, 0]))
    return sorted(out)
rows = {}
for side in ("left", "right"):
    m = trimesh.load(OUT + f"strip_{side}.stl"); R = []
    for x in np.arange(0, 131, 0.5):
        s = m.section(plane_origin=(x, 0, 0), plane_normal=(1, 0, 0))
        if s is None: continue
        segs = [np.c_[np.abs(s.vertices[e.points][:, 1]) - wall191(x), s.vertices[e.points][:, 2]] for e in s.entities]
        segs = [np.array(q) for q in segs]
        P = np.vstack(segs)
        band = P[(P[:, 1] > 184) & (P[:, 1] < 188.5)]
        face = band[:, 0].min() if len(band) else np.nan
        c191 = [c for c in crossings(segs, 191.0) if c < 0.8]
        c192 = [c for c in crossings(segs, 192.0) if c < 0.8]
        # top-surface profile: for u bins inside the wall, max Z of points in Z 186.5-197
        top = P[(P[:, 1] > 186.5) & (P[:, 1] < 197)]
        R.append((x, face, c191, c192, top))
    rows[side] = R
np.save(OUT + "strip_meas.npy", rows, allow_pickle=True)
for side, R in rows.items():
    print(f"\n{side}:  X  face_u | crossings Z191 | crossings Z192")
    for x, face, c1, c2, top in R:
        if x % 1 == 0:
            print(f"{x:5.0f} {face:6.2f} | {' '.join(f'{c:6.2f}' for c in c1):30s} | {' '.join(f'{c:6.2f}' for c in c2)}")
