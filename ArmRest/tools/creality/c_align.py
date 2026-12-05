"""Square the Creality mesh into the bin frame: +Z up (floor normal), Z=0 on the floor,
X along the bin's length, Y across. Saves the rotation to align.npz and prints wall angles."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import load, OUT
m = load()
V, F, N, A = m.vertices, m.faces, m.face_normals, m.area_faces
C = m.triangles_center

def cluster(d, ang=15):
    sel = N @ d > np.cos(np.radians(ang))
    v = (N[sel] * A[sel, None]).sum(0)
    return v / np.linalg.norm(v), sel

def unit(v): return v / np.linalg.norm(v)
s1, _ = cluster(unit(np.array([-0.931, 0.304, -0.2])))
s2, _ = cluster(unit(np.array([0.926, -0.285, 0.249])))
e1, _ = cluster(unit(np.array([-0.415, -0.526, 0.742])))
e2, _ = cluster(unit(np.array([0.409, 0.78, -0.474])))
for _ in range(3):
    s1, sel1 = cluster(s1, 8); s2, sel2 = cluster(s2, 8); e1, sel3 = cluster(e1, 8); e2, sel4 = cluster(e2, 8)
print("side normals", s1.round(3), s2.round(3), "angle between", np.degrees(np.arccos(-s1 @ s2)).round(2))
print("end normals", e1.round(3), e2.round(3), "angle", np.degrees(np.arccos(-e1 @ e2)).round(2))
# Up: perpendicular to the mean side axis and to the mean end axis's horizontal component.
side = unit(s1 - s2)
endax = unit(e1 - e2)
up0 = unit(np.cross(side, endax))
# orientation: normals point which way? centroid of side walls vs wall cluster
# floor: faces whose normal is near +/-up0
for sgn in (1, -1):
    d, sel = cluster(sgn * up0, 20)
    print("floor candidate", sgn, d.round(3), "area", round(A[sel].sum()))

# ---- refine floor plane by fitting the floor faces' centres (iterative, trimmed)
up, fsel = cluster(unit(np.array([-0.005, 0.624, 0.781])), 10)
hh = C @ up
fsel &= (hh > -464) & (hh < -453)          # the floor only, not the deck 193 mm above it
P = C[fsel]
for it in range(5):
    c0 = np.average(P, axis=0)
    _, _, vt = np.linalg.svd(P - c0, full_matrices=False)
    nrm = vt[2] if vt[2] @ up > 0 else -vt[2]
    r = (P - c0) @ nrm
    keep = np.abs(r - np.median(r)) < 2.0
    P = P[keep]
up = nrm
print("floor plane normal", up.round(4), "rms", np.std((P - c0) @ up).round(2), "n", len(P))
hz = (C - c0) @ up
# Inward-pointing normals? wall faces above the floor; compare side clusters' positions
def proj_h(v): return unit(v - (v @ up) * up)
sideH = proj_h(s1 - s2)            # from s2-wall facing to s1 facing
c1, c2 = C[sel1].mean(0), C[sel2].mean(0)
print("side cluster centroids separation along sideH:", ((c1 - c2) @ sideH).round(1),
      "(negative => normals point inward)")
inward = ((c1 - c2) @ sideH) < 0
xax = proj_h(e1 - e2)              # horizontal end axis, toward the e1-facing direction
yax = np.cross(up, xax)
for nm, n_ in (("s1", s1), ("s2", s2), ("e1", e1), ("e2", e2)):
    nn = n_ if inward else -n_
    print(f"{nm}: draft (inward normal up-component) = {np.degrees(np.arcsin(nn @ up)):.2f} deg")
np.savez(OUT + "align0.npz", up=up, xax=xax, yax=yax, c0=c0, inward=inward)
