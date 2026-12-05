"""Exact plane sections of the aligned Creality mesh, one per mm of height. For each z, the
cavity outline's four walls: front/rear X (model frame, +X rear) as medians over |Y| < 50, and
each side wall as a line Y = a + b*X fitted over its middle part. Writes slices.npz."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
d = np.load(OUT + "aligned.npz")
m = trimesh.Trimesh(d["V"], d["F"], process=False)
zs = np.arange(1.0, 236.0, 1.0)
secs = trimesh.intersections.mesh_multiplane(m, plane_origin=[0, 0, 0], plane_normal=[0, 0, 1], heights=zs)
segs = secs[0]                                     # list of (n,2,2) 2D segment arrays per height
rows = []
prev = dict(front=-90.0, rear=95.0, left=-92.0, right=90.0)
def pts_of(s):
    if len(s) == 0: return np.zeros((0, 2)), np.zeros(0)
    mid = s.mean(1); ln = np.linalg.norm(s[:, 1] - s[:, 0], axis=1); return mid, ln
out = {}
for z, s in zip(zs, segs):
    P, L = pts_of(np.asarray(s))
    if len(P) == 0: continue
    X, Y = P[:, 0], P[:, 1]
    r = {"z": z}
    # end walls: band |Y|<50; take points within 12 mm of the previous height's value
    for k, sgn in (("front", -1), ("rear", 1)):
        sel = (np.abs(Y) < 50) & (np.abs(X - prev[k]) < 12)
        if L[sel].sum() > 20:
            v = np.median(X[sel]); sel2 = sel & (np.abs(X - v) < 4)
            r[k] = np.average(X[sel2], weights=L[sel2]); r[k + "_len"] = L[sel2].sum(); prev[k] = r[k]
    # side walls: middle part between ends (stay 25 mm off each end wall)
    if "front" in r and "rear" in r:
        x0, x1 = r["front"] + 25, r["rear"] - 25
        for k in ("left", "right"):
            sel = (X > x0) & (X < x1) & (np.abs(Y - prev[k]) < 12)
            if L[sel].sum() > 40:
                v = np.median(Y[sel]); sel2 = sel & (np.abs(Y - v) < 4)
                A = np.c_[np.ones(sel2.sum()), X[sel2]]
                coef = np.linalg.lstsq(A * L[sel2, None] ** .5, Y[sel2] * L[sel2] ** .5, rcond=None)[0]
                res = Y[sel2] - A @ coef
                r[k] = coef; r[k + "_len"] = L[sel2].sum(); r[k + "_rms"] = res.std()
                r[k + "_cov"] = (X[sel2].min(), X[sel2].max())
                prev[k] = coef[0] + coef[1] * (x0 + x1) / 2
    out[z] = r
np.save(OUT + "slices.npy", out, allow_pickle=True)
print(" z   front    rear   length | left@mid right@mid width | plan-slope L/R (deg) | rms L/R | cover lenF/R/L/R")
for z in [1, 3, 5, 10, 15, 20, 25, 35, 45, 65, 85, 105, 125, 145, 160, 165, 170, 175, 178, 180, 182, 184, 186, 188, 190, 191, 192, 193, 194, 195, 196, 198, 200]:
    r = out.get(float(z), {})
    f, b = r.get("front", np.nan), r.get("rear", np.nan)
    xm = (f + b) / 2
    def at(k): c = r.get(k); return np.nan if c is None else c[0] + c[1] * xm
    def sl(k): c = r.get(k); return np.nan if c is None else np.degrees(np.arctan(c[1]))
    print(f"{z:3d} {f:7.1f} {b:7.1f} {b - f:7.1f} | {at('left'):7.1f} {at('right'):7.1f} {at('right') - at('left'):6.1f} |"
          f" {sl('left'):6.2f} {sl('right'):6.2f} | {r.get('left_rms', np.nan):4.2f} {r.get('right_rms', np.nan):4.2f} |"
          f" {r.get('front_len', 0):4.0f} {r.get('rear_len', 0):4.0f} {r.get('left_len', 0):4.0f} {r.get('right_len', 0):4.0f}")
