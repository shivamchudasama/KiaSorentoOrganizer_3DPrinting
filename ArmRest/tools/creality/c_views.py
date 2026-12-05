import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from c_load import load, OUT
m = load()
# area-weighted normal clustering: dominant directions
n = m.face_normals; a = m.area_faces
# fibonacci sphere bins
k = 2000; i = np.arange(k) + 0.5
phi = np.arccos(1 - 2 * i / k); th = np.pi * (1 + 5 ** 0.5) * i
dirs = np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
idx = np.argmax(n @ dirs.T, axis=1)
w = np.bincount(idx, weights=a, minlength=k)
for j in np.argsort(w)[::-1][:12]:
    print(np.round(dirs[j], 3), round(w[j]))
p = m.vertices[::3]
fig, ax = plt.subplots(1, 3, figsize=(21, 7))
for k_, (i0, i1) in enumerate([(0, 1), (0, 2), (1, 2)]):
    ax[k_].scatter(p[:, i0], p[:, i1], s=0.05, c=p[:, 3 - i0 - i1], cmap="viridis")
    ax[k_].set_aspect("equal"); ax[k_].set_title(f"axes {i0},{i1} coloured by {3-i0-i1}")
plt.savefig(OUT + "views_raw.png", dpi=70)
