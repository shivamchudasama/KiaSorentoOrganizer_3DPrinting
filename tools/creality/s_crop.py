"""Crop the final-frame scan around both slotted strips and write STLs for snapshots."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
d = np.load(OUT + "final.npz"); V, F = d["V"], d["F"]
for side, sgn in (("left", -1), ("right", 1)):
    c = V[F].mean(1)
    k = (sgn * c[:, 1] > 75) & (c[:, 2] > 165) & (c[:, 0] > -10) & (c[:, 0] < 135)
    m = trimesh.Trimesh(V, F[k], process=True); m.remove_unreferenced_vertices()
    m.export(OUT + f"strip_{side}.stl"); print(side, len(m.faces), m.bounds)
