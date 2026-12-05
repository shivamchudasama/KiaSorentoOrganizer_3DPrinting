import sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
d = np.load("s6_al.npz"); Q = d["P"].copy(); Q[:, 0] += 51; Q[:, 1] += 51
fig, ax = plt.subplots(1, 4, figsize=(24, 9))
walls = [("front +x", 0, 1, 1), ("rear -x", 0, 1, -1), ("+y side", 1, 0, 1), ("-y side", 1, 0, -1)]
for a_, (name, ax_n, ax_t, sgn) in zip(ax, walls):
    span = 50 if ax_n == 0 else 70
    for lo, hi, col in [(-span, -span/3, "r"), (-span/3, span/3, "g"), (span/3, span, "b")]:
        m = (Q[:, ax_t] > lo) & (Q[:, ax_t] < hi) & (sgn * Q[:, ax_n] > 60) & (Q[:, 2] > 60)
        a_.scatter(sgn * Q[m, ax_n], Q[m, 2], s=0.2, c=col, alpha=0.3)
    a_.set_title(name + " (r/g/b = thirds along wall)"); a_.grid(True); a_.set_aspect("equal"); a_.set_xlim(60, 230 if ax_n == 0 else 160); a_.set_ylim(60, 230)
plt.tight_layout(); plt.savefig("prof.png", dpi=55)
