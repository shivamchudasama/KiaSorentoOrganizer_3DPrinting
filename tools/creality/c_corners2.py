import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
d = np.load(OUT + "final.npz"); m = trimesh.Trimesh(d["V"], d["F"], process=False)
T = np.load(OUT + "table.npy", allow_pickle=True).item()["rows"]
fig, ax = plt.subplots(3, 4, figsize=(20, 15))
for i, z in enumerate((60, 120, 175)):
    s = trimesh.intersections.mesh_plane(m, [0, 0, 1], [0, 0, z]); P = s.mean(1)[:, :2]
    r = T[min(T, key=lambda k: abs(k - z))]; _, rear, front, lr, lf, rr, rf = r
    side = lambda a, b, X: a + (b - a) * (X - 70) / (-140)
    for j, (nm, Xe, ab, sx) in enumerate((("front-left", -front, (lr, lf), 1), ("front-right", -front, (rr, rf), 1),
                                          ("rear-left", -rear, (lr, lf), -1), ("rear-right", -rear, (rr, rf), -1))):
        sy = -np.sign(ab[0])
        u = (P[:, 0] - Xe) * sx                    # inward from the end wall
        v = (P[:, 1] - side(*ab, P[:, 0])) * sy    # inward from the side wall
        k = (u > -3) & (u < 22) & (v > -3) & (v < 22)
        a = ax[i, j]; a.plot(u[k], v[k], ".", ms=1)
        for rad, c in ((3, "g"), (6, "orange"), (10, "r")):
            t = np.linspace(np.pi, 1.5 * np.pi, 50); a.plot(rad + rad * np.cos(t), rad + rad * np.sin(t), c, lw=.8, label=f"r{rad}")
        a.set_aspect("equal"); a.set_xlim(-3, 22); a.set_ylim(-3, 22); a.grid(alpha=.3); a.set_title(f"Z {z} {nm}"); a.legend()
plt.tight_layout(); plt.savefig(OUT + "corners.png", dpi=50)
# floor fillet: XZ profile at Y=0 (front, rear walls) and YZ at X=-30 (side walls)
fig, ax = plt.subplots(1, 4, figsize=(20, 5))
for a, (nm, o, n, ax_i) in zip(ax, (("front Y=0", [0, 0, 0], [0, 1, 0], 0), ("rear Y=0", [0, 0, 0], [0, 1, 0], 0),
                                   ("left X=-30", [-30, 0, 0], [1, 0, 0], 1), ("right X=-30", [-30, 0, 0], [1, 0, 0], 1))):
    s = trimesh.intersections.mesh_plane(m, n, o).reshape(-1, 3)
    h = s[:, ax_i]
    if nm.startswith("front"): k = h < -90; h = h
    elif nm.startswith("rear"): k = h > 50
    elif nm.startswith("left"): k = h < -70
    else: k = h > 70
    k &= s[:, 2] < 20
    a.plot(h[k], s[k, 2], ".", ms=1); a.set_aspect("equal"); a.grid(alpha=.3); a.set_title(nm)
plt.tight_layout(); plt.savefig(OUT + "fillet.png", dpi=60)
