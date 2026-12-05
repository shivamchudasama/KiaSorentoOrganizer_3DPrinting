import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import OUT
S = np.load(OUT + "stripmaps.npy", allow_pickle=True).item()
xr, zr, cell = S["xr"], S["zr"], S["cell"]
xs = np.arange(xr[0], xr[1], cell) + cell / 2; zs = np.arange(zr[0], zr[1], cell) + cell / 2
for side, (img, dev, c) in S["maps"].items():
    print(f"\n{side}: per 2 mm column: pad bottom Z / pad top Z / proud depth (median dev Z 182-187) / |Y| face / data %")
    rows = []
    for x0 in np.arange(-6, 128, 2.0):
        cols = (xs >= x0) & (xs < x0 + 2)
        d = np.nanmedian(dev[:, cols], axis=1)              # per Z
        full = np.nanmedian(img[:, cols], axis=1)
        prou = d < -1.2
        zz = zs[prou & (zs > 174) & (zs < 200)]
        band = (zs > 182) & (zs < 187)
        pres = np.isfinite(img[np.ix_(band, cols)]).mean() * 100
        if len(zz):
            print(f"  X {x0:5.0f}: {zz.min():6.1f} {zz.max():6.1f}  {np.nanmedian(d[band]):5.2f}  {np.nanmedian(full[band]):6.2f}  {pres:4.0f}")
        else:
            print(f"  X {x0:5.0f}:   -      -     {np.nanmedian(d[band]):5.2f}  {np.nanmedian(full[band]):6.2f}  {pres:4.0f}")
