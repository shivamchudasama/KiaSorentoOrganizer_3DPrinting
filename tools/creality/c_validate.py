"""Signed distance of Creality scan points to the built model (STL export), per wall and height.
Positive = scan surface outside the model (model is inside the real wall = conservative)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
model = trimesh.load(sys.argv[1] if len(sys.argv) > 1 else OUT + "new_bin_cavity.stl")
print("model watertight", model.is_watertight, "volume L", round(model.volume / 1e6, 4))
P = np.load(OUT + "dense.npy").astype(float)
rng = np.random.default_rng(0)
X, Y, Z = P.T
# wall points only: above the floor objects, below the model top, away from the floor felt
sel = (Z > 20) & (Z < 192) & (np.abs(X) < 150) & (np.abs(Y) < 110)
Q = P[sel][rng.choice(sel.sum(), 200000, replace=False)]
sd = -trimesh.proximity.signed_distance(model, Q)       # trimesh: + inside; flip: + = outside model
near = np.abs(sd) < 8                                    # drop the rim/deck outside, the trim
Q, sd = Q[near], sd[near]
X, Y, Z = Q.T
cl = np.where(np.abs(Y) > 80, np.where(Y < 0, "left", "right"), np.where(X < 0, "front", "rear"))
print(f"all: n {len(sd)}, median {np.median(sd):+.2f}, |d| 90% {np.percentile(np.abs(sd), 90):.2f}, "
      f"min {sd.min():+.2f} (model outside the wall), 1% {np.percentile(sd, 1):+.2f}")
print(" wall   Z band     n   median   p5     p95")
for w in ("front", "rear", "left", "right"):
    for z0, z1 in ((20, 60), (60, 120), (120, 175), (175, 186), (186, 192)):
        k = (cl == w) & (Z >= z0) & (Z < z1)
        if w in ("left", "right") and z0 >= 175: k &= X < 0          # front half (strips apart)
        if k.sum() > 50:
            print(f" {w:5s} {z0:3d}-{z1:3d} {k.sum():6d}  {np.median(sd[k]):+.2f}  {np.percentile(sd[k], 5):+.2f}  {np.percentile(sd[k], 95):+.2f}")
for nm, k in (("strip pad faces (X 12-34, 48-90, 104-116, Z 187-190)",
               (np.abs(Y) > 80) & (Z > 187) & (Z < 190) & (((X > 12) & (X < 34)) | ((X > 48) & (X < 90)) | ((X > 104) & (X < 116)))),
              ("slots (X 39.5-43, 95-98, Z 182-187)", (np.abs(Y) > 80) & (Z > 182) & (Z < 187) & (((X > 39.5) & (X < 43)) | ((X > 95) & (X < 98))))):
    print(f" {nm}: n {k.sum()}, median {np.median(sd[k]):+.2f}, p5 {np.percentile(sd[k], 5):+.2f}, p95 {np.percentile(sd[k], 95):+.2f}")
