import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import OUT
d = np.load(OUT + "aligned.npz"); V, F = d["V"], d["F"]
fig, ax = plt.subplots(2, 2, figsize=(18, 16))
p = V[::2]
ax[0, 0].scatter(p[:, 0], p[:, 1], s=0.03, c=p[:, 2], cmap="turbo"); ax[0, 0].set_title("top: X (rear +) vs Y (right +), colour Z")
ax[0, 1].scatter(p[:, 0], p[:, 2], s=0.03, c=p[:, 1], cmap="turbo"); ax[0, 1].set_title("side: X vs Z, colour Y")
ax[1, 0].scatter(p[:, 1], p[:, 2], s=0.03, c=p[:, 0], cmap="turbo"); ax[1, 0].set_title("end: Y vs Z, colour X")
for z, c in zip([5, 25, 65, 105, 145, 175, 185, 190, 194, 200], plt.cm.tab10.colors):
    s = np.abs(V[:, 2] - z) < 0.5
    ax[1, 1].scatter(V[s, 0], V[s, 1], s=0.2, color=c, label=f"z={z}")
ax[1, 1].legend(markerscale=20); ax[1, 1].set_title("slices")
for a in ax.flat: a.set_aspect("equal"); a.grid(alpha=.3)
plt.tight_layout(); plt.savefig(OUT + "views_aligned.png", dpi=60)
