"""Plan corner radii (slices at Z 50/100/150) and the floor-to-wall fillet."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
d = np.load(OUT + "final.npz"); m = trimesh.Trimesh(d["V"], d["F"], process=False)
T = np.load(OUT + "table.npy", allow_pickle=True).item()["rows"]
for z in (50, 100, 150, 175):
    s = trimesh.intersections.mesh_plane(m, [0, 0, 1], [0, 0, z]); P = s.reshape(-1, 3)[:, :2]
    r = T[min(T, key=lambda k: abs(k - z))]
    zz, rear, front, lr, lf, rr, rf = r
    Xr, Xf = -rear, -front                     # model frame end walls
    def side(yr_, yf_, X): return yr_ + (yf_ - yr_) * (X - 70) / (-140)
    out = []
    for nm, Xe, (a, b) in (("front-left", Xf, (lr, lf)), ("front-right", Xf, (rr, rf)),
                           ("rear-left", Xr, (lr, lf)), ("rear-right", Xr, (rr, rf))):
        Ys = side(a, b, Xe); c = np.array([Xe, Ys])
        near = P[np.linalg.norm(P - c, axis=1) < 15]
        if len(near) < 10: out.append(f"{nm}: -"); continue
        # inward bisector direction
        inw = np.array([-np.sign(Xe), -np.sign(Ys)]) / np.sqrt(2)
        along = (near - c) @ inw; perp = np.abs((near - c) @ np.array([-inw[1], inw[0]]))
        dmin = np.median(along[perp < 0.7]) if (perp < 0.7).sum() else np.nan
        out.append(f"{nm}: r~{dmin / (np.sqrt(2) - 1):.1f}")
    print(f"Z {z}: " + ", ".join(out))
# floor fillet: profile of each wall in the bottom 15 mm, at the wall middle
P = np.load(OUT + "dense.npy").astype(float); X, Y, Z = P.T
for nm, sel, dist in (("left", (np.abs(X) < 40) & (Y < -70), lambda: -Y), ("right", (np.abs(X) < 40) & (Y > 70), lambda: Y),
                      ("rear", (np.abs(Y) < 40) & (X > 60), lambda: X), ("front", (np.abs(Y) < 40) & (X < -90), lambda: -X)):
    dd = dist()
    print(nm, "wall: innermost distance by Z:", " ".join(f"{z}:{np.min(dd[sel & (np.abs(Z - z) < 0.25)]):.1f}" if (sel & (np.abs(Z - z) < 0.25)).any() else f"{z}:-" for z in (0.5, 1, 1.5, 2, 3, 4, 5, 7, 10, 15)))
