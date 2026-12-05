"""Signed distance of scan points to a cavity STL in the strip region, by feature.
+ = scan surface outside the model's cavity (the model has material there the car does not);
- = scan surface inside the model's air (the car has material the model lacks)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
P = np.load(OUT + "dense.npy").astype(float)
X, Y, Z = P.T
sel = (np.abs(Y) > 82) & (X > 0) & (X < 124) & (Z > 172) & (Z < 192.2)
Q = P[sel]; X, Y, Z = Q.T
def wall191(x): return 96.18 - 0.02454 * x
u = np.abs(Y) - wall191(X)
T = [(12.7, 35.2), (47.7, 62.8), (73.9, 88.8), (102.8, 117.4)]
intab = np.zeros(len(X), bool)
for a, b in T: intab |= (X > a + 1) & (X < b - 1)
gaps = ((X > 39.5) & (X < 43)) | ((X > 94.5) & (X < 98))
pads = ((X > 9) & (X < 36)) | ((X > 47) & (X < 91)) | ((X > 102) & (X < 118))
regions = {
    "bevel (pads, Z 179-185)": pads & (Z > 179) & (Z < 185),
    "pad face (Z 185.5-187.5)": pads & (Z > 185.5) & (Z < 187.5) & (u < -3.5),
    "shelf between tabs (X 8-11, 65-72, 90.5-92.5)": (((X > 8) & (X < 11)) | ((X > 65) & (X < 72)) | ((X > 90.5) & (X < 92.5))) & (u > -4) & (u < -1) & (Z > 187.5),
    "tab faces (Z 189.5-192)": intab & (Z > 189.5) & (Z < 192) & (u < -3),
    "tab tops (tab 1, Z > 191.8)": (X > 14) & (X < 34) & (Z > 191.8) & (u > -3.6) & (u < -2.0),
    "slot floors + backs (behind tabs, Z > 188)": intab & (u > -1.6) & (Z > 188),
    "gaps (Z 178-188)": gaps & (Z > 178) & (Z < 188),
    "fins (Z 177-183)": (((X > 36.8) & (X < 38.2)) | ((X > 44.2) & (X < 46)) | ((X > 92) & (X < 93.3)) | ((X > 99.2) & (X < 101))) & (Z > 177) & (Z < 183) & (u < -3),
    "upper wall between tabs (Z 189-192)": ~intab & ~gaps & (u > -1.5) & (Z > 190),
}
for f in sys.argv[1:]:
    m = trimesh.load(f)
    sd = -trimesh.proximity.signed_distance(m, Q)
    print(f"\n{f.split('/')[-1]}: all strip-region points n {len(sd)}, median {np.median(sd):+.2f}, |d| 90% {np.percentile(np.abs(sd), 90):.2f}")
    for nm, k in regions.items():
        if k.sum() < 20: print(f"  {nm:48s} n {k.sum()}"); continue
        s = sd[k]
        print(f"  {nm:48s} n {k.sum():5d}  median {np.median(s):+.2f}  p5 {np.percentile(s, 5):+.2f}  p95 {np.percentile(s, 95):+.2f}  |d|90 {np.percentile(np.abs(s), 90):.2f}")
