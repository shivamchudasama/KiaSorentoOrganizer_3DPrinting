"""Section table from the Creality scan (final frame: model frame, throat-centred), in the
bin_geometry.py row format, plus corner radii and the floor fillet.
Rows: (z, rear, front, left_rear, left_front, right_rear, right_front) in the TABLE frame
(x forward = -X, y = car's right = +Y); side walls evaluated at x = -/+70 (X = +70 rear, -70 front)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
d = np.load(OUT + "final.npz"); m = trimesh.Trimesh(d["V"], d["F"], process=False)
def slice_pts(z):
    s = trimesh.intersections.mesh_plane(m, [0, 0, 1], [0, 0, z])
    mid = s.mean(1)[:, :2]; ln = np.linalg.norm(s[:, 1] - s[:, 0], axis=1)
    return mid, ln
FIXED = {}
def walls(z, prev):
    P, L = slice_pts(z); X, Y = P.T; r = {}
    for k, sgn in (("front", -1), ("rear", 1)):
        sel = (np.abs(Y) < 50) & (np.abs(X - prev[k]) < 10)
        v = np.median(X[sel]); s2 = sel & (np.abs(X - v) < 3); r[k] = np.average(X[s2], weights=L[s2])
    x0 = r["front"] + 25
    x1 = (r["rear"] - 25) if z < 176 else 0.0        # above the throat: front half only (strips)
    for k, sgn in (("left", -1), ("right", 1)):
        sel = (X > x0) & (X < x1) & (np.abs(Y - prev[k]) < 8) & (sgn * Y > 70)
        v = np.median(Y[sel]); s2 = sel & (np.abs(Y - v) < 3)
        w = L[s2]; A = np.c_[np.ones(s2.sum()), X[s2]]
        if z >= 176:     # front half only: hold the plan slope at the throat's, fit the offset
            b = FIXED[k]; c = np.array([np.average(Y[s2] - b * X[s2], weights=w), b])
        else:
            c = np.linalg.lstsq(A * w[:, None] ** .5, Y[s2] * w ** .5, rcond=None)[0]
        r[k] = c; r[k + "_rms"] = np.std(Y[s2] - A @ c)
    for k in ("front", "rear"): prev[k] = r[k]
    for k in ("left", "right"): prev[k] = r[k][0]
    return r
prev = dict(front=-123.4, rear=123.3, left=-94.6, right=94.6)
zs_all = [175, 170, 160, 145, 125, 105, 85, 65, 45, 25, 15, 10, 5, 3, 2]
out = {}
for z in zs_all: out[z] = walls(z, prev)
FIXED.update(left=out[175]["left"][1], right=out[175]["right"][1])
prev = dict(front=out[175]["front"], rear=out[175]["rear"], left=out[175]["left"][0], right=out[175]["right"][0])
for z in [178, 180, 182, 185, 187, 188, 189, 190, 191, 192, 192.5]:
    out[z] = walls(z, prev)
def row(z, r):
    f, b = r["front"], r["rear"]
    yl = lambda x: r["left"][0] + r["left"][1] * x; yr = lambda x: r["right"][0] + r["right"][1] * x
    # table frame: x_fwd = -X; rear station X = +70 -> x_fwd = -70 ("_rear"), front station X = -70
    return (z, -b, -f, yl(70), yl(-70), yr(70), yr(-70))
print("measured rows (table frame: z, rear, front, left_rear, left_front, right_rear, right_front) + side rms")
rows = {}
for z in sorted(out):
    rw = row(z, out[z]); rows[z] = rw
    print("(%6.1f, %7.2f, %7.2f, %7.2f, %7.2f, %6.2f, %6.2f),   # rms L %.2f R %.2f, plan slope L %.2f R %.2f deg" % (
        *rw, out[z]["left_rms"], out[z]["right_rms"], np.degrees(np.arctan(out[z]["left"][1])), np.degrees(np.arctan(out[z]["right"][1]))))
# Z = 0: extrapolate each value linearly from 5-25 (floor fillet hides the bottom)
zz = np.array([10, 15, 25.0]); M = np.array([rows[z][1:] for z in zz])
r0 = [np.polyval(np.polyfit(zz, M[:, i], 1), 0.0) for i in range(6)]
print("Z=0 extrapolated:", "(0.0, " + ", ".join(f"{v:.2f}" for v in r0) + ")")
np.save(OUT + "table.npy", {"rows": rows, "r0": r0}, allow_pickle=True)
