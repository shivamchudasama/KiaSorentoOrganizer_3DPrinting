"""Shift the aligned mesh so X = Y = 0 is the throat centre (Z = 175), as in the model frame.
Throat: end walls by median over |Y| < 50; Y centre = mean of both side lines at the throat's
mid-length. Writes final.npz (V, F) and prints the offsets."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import OUT
d = np.load(OUT + "aligned.npz"); V = d["V"].copy()
# Roll about X: the felt floor is tilted ~0.38 deg across against the moulded bin. Rolling by
# ROLL makes both side drafts equal and both side crests equal (c_crest.py); pitch stays on the floor.
ROLL = np.radians(-0.38)
Rx = np.array([[1, 0, 0], [0, np.cos(ROLL), -np.sin(ROLL)], [0, np.sin(ROLL), np.cos(ROLL)]])
V = V @ Rx.T
import trimesh
segs = trimesh.intersections.mesh_plane(trimesh.Trimesh(V, d["F"], process=False), [0, 0, 1], [0, 0, 175.0])
Pm = segs.mean(1); X, Y = Pm[:, 0], Pm[:, 1]
mid = np.abs(Y - np.median(Y)) < 50
xf = np.median(X[mid & (X < np.median(X) - 80)]); xr = np.median(X[mid & (X > np.median(X) + 80)])
cx = (xf + xr) / 2
band = np.abs(X - cx) < 60
yl = np.median(Y[band & (Y < np.median(Y) - 60)]); yr = np.median(Y[band & (Y > np.median(Y) + 60)])
cy = (yl + yr) / 2
print(f"throat at Z 175: length {xr - xf:.2f}, mid width {yr - yl:.2f}")
V[:, 0] -= cx; V[:, 1] -= cy
print(f"throat centre in the aligned frame: X {cx:.2f}, Y {cy:.2f}")
np.savez(OUT + "final.npz", V=V, F=d["F"])
