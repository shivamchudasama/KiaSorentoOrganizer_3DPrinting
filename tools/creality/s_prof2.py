"""Median profiles over X ranges, from the saved sections: innermost u per Z (pad/bevel), and the
top-surface Z per u bin (shelf, tab, slot)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
from c_load import OUT
def wall191(x): return 96.18 - 0.02454 * x
zs = np.arange(172, 197.1, 1.0); us = np.arange(-7, 1.01, 0.25)
ranges = {"pad1/T1 15-33": (15, 33), "notch 7-11": (7, 11), "pad2/T2 50-61": (50, 61), "notch 65-72": (65, 72),
          "T3 76-87": (76, 87), "gap 90-93": (90, 93), "T4 105-116": (105, 116), "rear 120-126": (120, 126),
          "slot 39-43": (39, 43), "slot 95-98": (95, 98)}
for side in ("left", "right"):
    m = trimesh.load(OUT + f"strip_{side}.stl")
    print(f"\n===== {side}")
    for name, (a, b) in ranges.items():
        inner, tops = [], []
        for x in np.arange(a, b + 0.01, 0.5):
            s = m.section(plane_origin=(x, 0, 0), plane_normal=(1, 0, 0))
            pts = np.vstack([s.vertices[e.points] for e in s.entities])
            # densify
            segs = [s.vertices[e.points] for e in s.entities]
            D = []
            for p in segs:
                for i in range(len(p) - 1):
                    t = np.linspace(0, 1, 8)[:, None]; D.append(p[i] + t * (p[i + 1] - p[i]))
            D = np.vstack(D); u = np.abs(D[:, 1]) - wall191(x); z = D[:, 2]
            inner.append([np.min(u[np.abs(z - zz) < 0.3]) if np.any(np.abs(z - zz) < 0.3) else np.nan for zz in zs])
            tops.append([np.max(z[(np.abs(u - uu) < 0.125) & (z < 199)]) if np.any((np.abs(u - uu) < 0.125) & (z < 199)) else np.nan for uu in us])
        inner, tops = np.nanmedian(inner, 0), np.nanmedian(tops, 0)
        print(f"-- {name}\n  innermost u by Z: " + " ".join(f"{z:.0f}:{v:.1f}" for z, v in zip(zs, inner)))
        print("  top Z by u:       " + " ".join(f"{u:.2f}:{v:.1f}" for u, v in zip(us, tops) if np.isfinite(v)))
