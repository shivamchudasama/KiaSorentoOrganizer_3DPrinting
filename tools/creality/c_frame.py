"""Aligned copy of the Creality mesh in the MODEL frame (right-handed, proper rotation):
+X rear (lid hinge, the 16.5 deg wall), +Y = car's right, +Z up, z = 0 on the floor plane.
x, y origin: provisional (floor centre); later shifted to the throat. Saves aligned.npz."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import load, OUT
a = np.load(OUT + "align0.npz")
up, c0 = a["up"], a["c0"]
m = load()
N, A, C = m.face_normals, m.area_faces, m.triangles_center
def unit(v): return v / np.linalg.norm(v)
def hz(v): return unit(v - (v @ up) * up)
def cluster(d, ang=8):
    sel = N @ d > np.cos(np.radians(ang)); v = (N[sel] * A[sel, None]).sum(0); return unit(v), sel
s1, _ = cluster(unit(np.array([-0.928, 0.322, -0.19])))
s2, _ = cluster(unit(np.array([0.909, -0.313, 0.276])))
e_rear, _ = cluster(unit(np.array([-0.373, -0.523, 0.766])))    # 16.5 deg wall's inward normal
e_front, _ = cluster(unit(np.array([0.378, 0.787, -0.488])))
fwd0 = hz(e_rear - e_front)        # rear wall's inward normal points forward
across = hz(s1 - s2)               # bisector of the side walls (inward normals)
if across @ np.cross(fwd0, up) < 0: across = -across     # make it point to the right
yr = across
xf = unit(np.cross(yr, up))        # forward, perpendicular to the side-wall bisector
print("yaw between end-wall axis and side-wall square:", np.degrees(np.arccos(np.clip(xf @ fwd0, -1, 1))).round(2), "deg")
R = np.vstack([xf, yr, up])        # rows: new axes
V = (m.vertices - c0) @ R.T
Vn = m.vertex_normals @ R.T
fl = np.abs(V[:, 2]) < 2
V[:, 0] -= np.median(V[fl, 0]); V[:, 1] -= np.median(V[fl, 1])
Fn = m.face_normals @ R.T
# which side is s1?
print("s1 is the", "LEFT" if (s1 @ R.T)[1] > 0 else "RIGHT", "wall (inward normal y:", (s1 @ R.T)[1].round(3), ")")
for nm, n_ in (("left", s1 if (s1 @ R.T)[1] > 0 else s2), ("right", s2 if (s1 @ R.T)[1] > 0 else s1),
               ("front", e_front), ("rear", e_rear)):
    nn = n_ @ R.T
    print(f"  {nm:5s} wall: draft {np.degrees(np.arcsin(nn[2])):.2f} deg, plan angle {np.degrees(np.arctan2(nn[0], nn[1])) if nm in ('left','right') else np.degrees(np.arctan2(nn[1], nn[0])):.2f}")
print("z range", V[:, 2].min().round(1), V[:, 2].max().round(1))
print("x range", V[:, 0].min().round(1), V[:, 0].max().round(1), "y range", V[:, 1].min().round(1), V[:, 1].max().round(1))
np.savez(OUT + "aligned.npz", V=V, F=m.faces, Vn=Vn, Fn=Fn, R=R, c0=c0)
