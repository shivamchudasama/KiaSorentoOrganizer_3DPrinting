"""Unrolled depth maps of the four walls (innermost surface per 0.5 mm cell), relative to a
plane fitted to the wall over Z 60-170. Shows the strips, windows, fins and holes."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
d = np.load(OUT + "aligned.npz"); V = d["V"]
# densify: add face centroids and edge midpoints for better cell coverage
F = d["F"]; T = V[F]
P = np.vstack([V, T.mean(1), (T[:, 0] + T[:, 1]) / 2, (T[:, 1] + T[:, 2]) / 2, (T[:, 0] + T[:, 2]) / 2])
cell = 0.5
def depthmap(u, w, depth, ur, wr, inner_is_min):
    iu = np.floor((u - ur[0]) / cell).astype(int); iw = np.floor((w - wr[0]) / cell).astype(int)
    nu, nw = int((ur[1] - ur[0]) / cell), int((wr[1] - wr[0]) / cell)
    ok = (iu >= 0) & (iu < nu) & (iw >= 0) & (iw < nw)
    img = np.full((nw, nu), np.inf if inner_is_min else -np.inf)
    f = np.minimum.at if inner_is_min else np.maximum.at
    f(img, (iw[ok], iu[ok]), depth[ok])
    img[~np.isfinite(img)] = np.nan
    return img
res = {}
X, Y, Z = P.T
for name, sel, u, w, dep, ur, wr in [
    ("left",  (Y < -80) & (Y > -125) & (Z > 2), X, Z, -Y, (-115, 165), (0, 205)),     # depth = outward distance
    ("right", (Y > 80) & (Y < 125) & (Z > 2), X, Z, Y, (-115, 165), (0, 205)),
    ("front", (X < -80) & (X > -130) & (Z > 2), Y, Z, -X, (-105, 105), (0, 205)),
    ("rear",  (X > 85) & (X < 165) & (Z > 2), Y, Z, X, (-105, 105), (0, 205))]:
    img = depthmap(u[sel], w[sel], dep[sel], ur, wr, True)
    # plane fit over Z 60-170 rows: depth = a + b*u + c*z
    uu, ww = np.meshgrid(np.arange(ur[0], ur[1], cell) + cell / 2, np.arange(wr[0], wr[1], cell) + cell / 2)
    m = np.isfinite(img) & (ww > 60) & (ww < 170)
    for _ in range(4):
        A = np.c_[np.ones(m.sum()), uu[m], ww[m]]
        c = np.linalg.lstsq(A, img[m], rcond=None)[0]; r = img[m] - A @ c
        k = np.abs(r) < 3 * np.std(r) + 0.3; mm = np.flatnonzero(m); m.flat[mm[~k]] = False
    dev = img - (c[0] + c[1] * uu + c[2] * ww)
    res[name] = dict(img=img, dev=dev, ext=(ur[0], ur[1], wr[0], wr[1]), coef=c)
    print(f"{name}: plane depth = {c[0]:.2f} + {c[1]:.4f}*u + {c[2]:.4f}*z  "
          f"(plan angle {np.degrees(np.arctan(c[1])):.2f} deg, draft {np.degrees(np.arctan(c[2])):.2f} deg),"
          f" coverage {np.isfinite(img).mean() * 100:.0f}%")
np.save(OUT + "walls.npy", res, allow_pickle=True)
fig, ax = plt.subplots(4, 1, figsize=(16, 30))
for a, (k, r) in zip(ax, res.items()):
    im = a.imshow(r["dev"], origin="lower", extent=r["ext"], cmap="RdBu_r", vmin=-8, vmax=8, aspect="equal")
    a.set_title(f"{k} wall: depth behind fitted plane (mm, red = further out)"); plt.colorbar(im, ax=a, shrink=.6)
    a.set_xlabel("X (rear +)" if k in ("left", "right") else "Y (right +)"); a.grid(alpha=.3)
    a.set_xticks(np.arange(r["ext"][0], r["ext"][1], 10), minor=True); a.set_yticks(np.arange(0, 205, 10))
plt.tight_layout(); plt.savefig(OUT + "walls_unrolled.png", dpi=55)
