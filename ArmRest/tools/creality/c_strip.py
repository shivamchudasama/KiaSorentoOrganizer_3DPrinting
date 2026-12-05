"""Zoomed maps of the upper side walls (final frame): innermost |Y| relative to the side wall's
line at Z 150-172 carried straight up (negative = proud of the wall, into the bin)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
P = np.load(OUT + "dense.npy").astype(float); X, Y, Z = P.T
cell = 0.5; xr, zr = (-120, 160), (140, 202)
nu, nw = int((xr[1] - xr[0]) / cell), int((zr[1] - zr[0]) / cell)
uu, ww = np.meshgrid(np.arange(xr[0], xr[1], cell) + cell / 2, np.arange(zr[0], zr[1], cell) + cell / 2)
fig, ax = plt.subplots(2, 1, figsize=(22, 12)); maps = {}
for a, (side, sgn) in zip(ax, (("left", -1), ("right", 1))):
    s = (sgn * Y > 80) & (sgn * Y < 115) & (Z > zr[0]) & (Z < zr[1]) & (X > xr[0]) & (X < xr[1])
    iu = ((X[s] - xr[0]) / cell).astype(int); iw = ((Z[s] - zr[0]) / cell).astype(int)
    img = np.full((nw, nu), np.inf); np.minimum.at(img, (iw, iu), sgn * Y[s]); img[~np.isfinite(img)] = np.nan
    # wall model: |Y| = a + b*X + c*Z fitted over Z 150-172, X -90..120 (below the strip and fins)
    m = np.isfinite(img) & (ww > 150) & (ww < 172) & (uu > -90) & (uu < 120)
    A = np.c_[np.ones(m.sum()), uu[m], ww[m]]; c = np.linalg.lstsq(A, img[m], rcond=None)[0]
    dev = img - (c[0] + c[1] * uu + c[2] * ww); maps[side] = (img, dev, c)
    print(f"{side}: wall |Y| = {c[0]:.2f} + {c[1]:.4f} X + {c[2]:.4f} Z  (rms {np.nanstd(img[m] - A @ c):.2f})")
    im = a.imshow(dev, origin="lower", extent=(*xr, *zr), cmap="RdBu_r", vmin=-5, vmax=5, aspect="equal")
    a.set_title(f"{side} side wall: innermost surface minus wall plane (blue = proud into the bin)")
    a.set_xticks(np.arange(xr[0], xr[1] + 1, 10)); a.set_yticks(np.arange(zr[0], zr[1] + 1, 5)); a.grid(alpha=.4)
    plt.colorbar(im, ax=a, shrink=.8)
plt.tight_layout(); plt.savefig(OUT + "strips.png", dpi=55)
np.save(OUT + "stripmaps.npy", {"maps": maps, "xr": xr, "zr": zr, "cell": cell}, allow_pickle=True)
