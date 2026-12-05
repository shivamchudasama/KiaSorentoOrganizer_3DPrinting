"""Exact plane sections X = const through both strips: Y-Z profiles (|Y| outward)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
xs = [float(a) for a in sys.argv[1].split(",")]
fig, ax = plt.subplots(2, len(xs), figsize=(3.2 * len(xs), 9), sharey=True)
for r, side in enumerate(("left", "right")):
    m = trimesh.load(OUT + f"strip_{side}.stl")
    for c, x in enumerate(xs):
        s = m.section(plane_origin=(x, 0, 0), plane_normal=(1, 0, 0))
        a = ax[r, c]
        if s is not None:
            for e in s.entities:
                p = s.vertices[e.points]
                a.plot(np.abs(p[:, 1]), p[:, 2], "k-", lw=.8)
        a.set_xlim(84, 100); a.set_ylim(170, 200); a.set_aspect("equal"); a.grid(alpha=.4)
        a.set_xticks(range(84, 101, 2)); a.set_yticks(range(170, 201, 2)); a.tick_params(labelsize=6)
        a.set_title(f"{side} X={x:g}", fontsize=8)
plt.tight_layout(); plt.savefig(OUT + sys.argv[2], dpi=80)
