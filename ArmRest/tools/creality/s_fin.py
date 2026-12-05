import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
def wall191(x): return 96.18 - 0.02454 * x
zs = np.arange(172, 191.1, 1.0)
for side in ("left", "right"):
    m = trimesh.load(OUT + f"strip_{side}.stl"); print("=====", side)
    for x in [33, 35, 36, 36.5, 37, 37.5, 38, 44, 44.5, 45, 45.5, 46, 47, 50, 89, 90, 91, 92, 92.5, 93, 99.5, 100, 100.5, 101, 102, 118, 120, 122, 124, 126]:
        s = m.section(plane_origin=(x, 0, 0), plane_normal=(1, 0, 0))
        D = []
        for e in s.entities:
            p = s.vertices[e.points]
            for i in range(len(p) - 1):
                t = np.linspace(0, 1, 8)[:, None]; D.append(p[i] + t * (p[i + 1] - p[i]))
        D = np.vstack(D); u = np.abs(D[:, 1]) - wall191(x); z = D[:, 2]
        v = [np.min(u[np.abs(z - zz) < 0.3]) for zz in zs]
        print(f"X {x:5.1f}: " + " ".join(f"{q:5.1f}" for q in v))
    print("Z      : " + " ".join(f"{q:5.0f}" for q in zs))
