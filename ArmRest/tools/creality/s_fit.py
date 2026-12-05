"""Fit the strip constants (pooled left/right) in d = mm into the bin from the side wall's line at
the throat (model's symmetric table): d = -1.744 - u, u = |Y| - wall191(X)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import OUT
R = np.load(OUT + "strip_meas.npy", allow_pickle=True).item()
D = lambda u: -1.744 - np.asarray(u)
def fit(xs, ys):
    A = np.c_[np.ones(len(xs)), xs]; c = np.linalg.lstsq(A, ys, rcond=None)[0]
    r = ys - A @ c; return c, np.abs(r).max(), np.std(r)
face = {s: {x: f for x, f, *_ in R[s]} for s in R}
print("pad face lines d(x) = a + b x  -> values at ends")
for x0, x1 in ((9.5, 37), (45.5, 92.5), (100.5, 126.5)):
    xs, ys = [], []
    for s in R:
        for x, f in face[s].items():
            if x0 <= x <= x1 and np.isfinite(f): xs.append(x); ys.append(D(f))
    c, mx, sd = fit(np.array(xs), np.array(ys))
    print(f"  {x0}-{x1}: d = {c[0]:.3f} + {c[1]:.5f} x   max res {mx:.2f} sd {sd:.2f}; d({x0}) {c[0]+c[1]*x0:.2f} d({x1}) {c[0]+c[1]*x1:.2f}")
print("tabs (3 crossings at Z 191; middle 80%)")
for t0, t1 in ((13, 35), (48, 62.5), (74.5, 88.5), (103.5, 117)):
    fr, bk, wl = [], [], []
    for s in R:
        for x, f, c1, c2, top in R[s]:
            if t0 + 1.5 <= x <= t1 - 1.5 and len(c1) == 3:
                fr.append(D(c1[0])); bk.append(D(c1[1])); wl.append(D(c1[2]))
            if t0 + 1.5 <= x <= t1 - 1.5 and len(c2) == 3 and len(c1) != 3 and False: pass
    fr, bk, wl = map(np.array, (fr, bk, wl))
    pf = np.median([D(face[s][x]) for s in R for x in face[s] if t0 <= x <= t1])
    print(f"  {t0}-{t1}: n {len(fr)} face d {np.median(fr):.2f} (pad {pf:.2f}, setback {pf-np.median(fr):.2f})  back d {np.median(bk):.2f}"
          f"  thick {np.median(fr-bk):.2f}  wall d {np.median(wl):.2f}  slot {np.median(bk-wl):.2f}")
print("upper wall at Z 191 (single crossing, outside tabs)")
xs, ys = [], []
for s in R:
    for x, f, c1, c2, top in R[s]:
        if len(c1) >= 1 and 2 <= x <= 118 and not any(t0 - 1 <= x <= t1 + 1 for t0, t1 in ((13, 35), (48, 63), (74, 89), (103, 117.5))):
            xs.append(x); ys.append(D(c1[-1]))
c, mx, sd = fit(np.array(xs), np.array(ys)); print(f"  d = {c[0]:.3f} + {c[1]:.5f} x  max res {mx:.2f} sd {sd:.2f}")
for xa in (0, 40, 80, 120): print(f"    d({xa}) = {c[0]+c[1]*xa:.2f}")
