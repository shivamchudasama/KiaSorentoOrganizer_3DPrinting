"""Innermost wall surface per (station, Z) cell, final frame. depth = distance out from the
centre (|Y| for side walls, -X front, +X rear). Cells 1 mm wide around each station, 0.5 mm in Z."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import OUT
d = np.load(OUT + "final.npz"); V, F = d["V"], d["F"]; T = V[F]
P = np.vstack([V, T.mean(1), (T[:, 0] + T[:, 1]) / 2, (T[:, 1] + T[:, 2]) / 2, (T[:, 0] + T[:, 2]) / 2])
np.save(OUT + "dense.npy", P.astype(np.float32))
X, Y, Z = P.T
def inner(sel, dep, half=0.5):
    return np.nan if not sel.any() else np.min(dep[sel])
zs = [150, 160, 165, 170, 175, 178, 180, 182, 184, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197]
print("innermost |Y| of each side wall (left / right), by X station; '-' = no data")
xs = [-110, -100, -90, -70, -50, -30, -10, 0, 5, 10, 20, 30, 45, 60, 70, 80, 90, 105, 115, 125, 135]
print("   Z " + "".join(f"{x:>12d}" for x in xs))
for z in zs:
    line = f"{z:5d}"
    for x in xs:
        s = (np.abs(X - x) < 0.5) & (np.abs(Z - z) < 0.25)
        sl_ = s & (Y < -80) & (Y > -130); sr = s & (Y > 80) & (Y < 130)
        l = np.min(-Y[sl_]) if sl_.any() else np.nan; r = np.min(Y[sr]) if sr.any() else np.nan
        line += f"  {l:5.1f}/{r:5.1f}"
    print(line.replace("nan", "  -"))
print("\ninnermost X of the end walls (front -X shown as distance / rear), by Y station")
ys = [-90, -80, -60, -40, -20, 0, 20, 40, 60, 80, 90]
print("   Z " + "".join(f"{y:>13d}" for y in ys))
for z in [5, 25, 65, 105, 145] + zs:
    line = f"{z:5d}"
    for y in ys:
        s = (np.abs(Y - y) < 0.5) & (np.abs(Z - z) < 0.25)
        sf = s & (X < -60) & (X > -140); sr = s & (X > 60) & (X < 170)
        f = np.min(-X[sf]) if sf.any() else np.nan; r = np.min(X[sr]) if sr.any() else np.nan
        line += f"  {f:5.1f}/{r:5.1f}"
    print(line.replace("nan", "  -"))
