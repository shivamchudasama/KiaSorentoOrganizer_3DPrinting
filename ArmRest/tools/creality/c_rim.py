"""Vertical cross-sections of the upper bin: side walls at X stations, end walls at Y stations."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
d = np.load(OUT + "aligned.npz"); m = trimesh.Trimesh(d["V"], d["F"], process=False)
def section(origin, normal):
    seg = trimesh.intersections.mesh_plane(m, plane_normal=normal, plane_origin=origin)
    return seg.reshape(-1, 3)
xs = [-95, -75, -50, -25, 0, 10, 25, 45, 60, 80, 100, 120]
fig, ax = plt.subplots(2, 2, figsize=(20, 16))
cm = plt.cm.turbo(np.linspace(0, 1, len(xs)))
for x0, c in zip(xs, cm):
    P = section([x0, 0, 0], [1, 0, 0])
    P = P[P[:, 2] > 140]
    for a, sgn in ((ax[0, 0], -1), (ax[0, 1], 1)):
        s = P[np.sign(P[:, 1]) == sgn]
        a.plot(s[:, 1], s[:, 2], ".", ms=1.5, color=c, label=f"X={x0}")
for a, t in ((ax[0, 0], "LEFT wall profiles (Y vs Z) at X stations"), (ax[0, 1], "RIGHT wall profiles")):
    a.set_title(t); a.legend(markerscale=8, fontsize=8); a.set_aspect("equal"); a.grid(alpha=.3)
ax[0, 0].set_xlim(-125, -85); ax[0, 1].set_xlim(85, 125)
for y0, c in zip([-80, -50, -20, 0, 20, 50, 80], plt.cm.viridis(np.linspace(0, 1, 7))):
    P = section([0, y0, 0], [0, 1, 0]); P = P[P[:, 2] > 120]
    s = P[P[:, 0] < 0]; ax[1, 0].plot(s[:, 0], s[:, 2], ".", ms=1.5, color=c, label=f"Y={y0}")
    s = P[P[:, 0] > 0]; ax[1, 1].plot(s[:, 0], s[:, 2], ".", ms=1.5, color=c, label=f"Y={y0}")
ax[1, 0].set_title("FRONT wall profiles (X vs Z)"); ax[1, 1].set_title("REAR wall profiles (X vs Z)")
ax[1, 0].set_xlim(-140, -90); ax[1, 1].set_xlim(120, 210)
for a in ax[1]: a.legend(markerscale=8); a.set_aspect("equal"); a.grid(alpha=.3)
plt.tight_layout(); plt.savefig(OUT + "rim_profiles.png", dpi=60)
