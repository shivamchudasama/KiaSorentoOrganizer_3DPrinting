"""Top-surface height map of the strips' upper part, in (X, u): u = |Y| minus the upper wall line
(the section table's side wall at Z 191, symmetric), negative = into the bin."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
P = np.load(OUT + "dense.npy").astype(float); X, Y, Z = P.T
def wall191(x):   # symmetric half-width at Z 191: rear (X=+70) 94.46, front (X=-70) 97.895
    return 96.18 - 0.02454 * x
xr, ur, cx, cu = (-5, 132), (-7, 1), 0.5, 0.2
fig, ax = plt.subplots(2, 1, figsize=(24, 9)); H = {}
for a, (side, sgn) in zip(ax, (("left", -1), ("right", 1))):
    u = sgn * Y - wall191(X)
    s = (u > ur[0]) & (u < ur[1]) & (X > xr[0]) & (X < xr[1]) & (Z > 183) & (Z < 199)
    ix = ((X[s] - xr[0]) / cx).astype(int); iu = ((u[s] - ur[0]) / cu).astype(int)
    h = np.full((int((ur[1] - ur[0]) / cu), int((xr[1] - xr[0]) / cx)), -np.inf)
    np.maximum.at(h, (iu, ix), Z[s]); h[~np.isfinite(h)] = np.nan; H[side] = h
    im = a.imshow(h, origin="lower", extent=(*xr, *ur), cmap="turbo", vmin=187, vmax=197, aspect=2.5)
    a.set_xticks(np.arange(xr[0], xr[1], 5)); a.set_yticks(np.arange(ur[0], ur[1] + .1, 1)); a.grid(alpha=.5)
    a.set_title(f"{side}: top-surface Z, u = |Y| - wall(191)"); plt.colorbar(im, ax=a)
plt.tight_layout(); plt.savefig(OUT + "strip_top.png", dpi=60)
np.save(OUT + "strip_top.npy", {"H": H, "xr": xr, "ur": ur, "cx": cx, "cu": cu}, allow_pickle=True)
