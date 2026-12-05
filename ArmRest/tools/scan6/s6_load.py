"""Load scan 6 mesh, fit the floor, square the bin, save an aligned point sample."""
import sys, numpy as np
obj = sys.argv[1]; out = sys.argv[2]
V, F = [], []
for line in open(obj):
    if line.startswith("v "):
        V.append([float(t) for t in line.split()[1:4]])
    elif line.startswith("f "):
        F.append([int(t.split("/")[0]) - 1 for t in line.split()[1:4]])
V = np.array(V) * 1000.0; F = np.array(F)
print("verts", V.shape, "faces", F.shape, "bounds", V.min(0).round(1), V.max(0).round(1))
# sample surface ~ 2 pts / mm^2
a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
n = np.cross(b - a, c - a); area = np.linalg.norm(n, axis=1) / 2; nrm = n / np.maximum(2 * area[:, None], 1e-12)
print("area m2", area.sum() / 1e6, "median edge mm", np.median(np.linalg.norm(b - a, axis=1)).round(2))
rng = np.random.default_rng(0)
cnt = rng.poisson(area * 2.0)
idx = np.repeat(np.arange(len(F)), cnt)
u, v = rng.random(len(idx)), rng.random(len(idx)); m = u + v > 1; u[m], v[m] = 1 - u[m], 1 - v[m]
P = a[idx] + (b[idx] - a[idx]) * u[:, None] + (c[idx] - a[idx]) * v[:, None]; N = nrm[idx]
# ARKit: +Y up. Floor: points with near-vertical normals in the lowest cluster
up = np.abs(N[:, 1]) > 0.95
ys = P[up, 1]; h, e = np.histogram(ys, bins=np.arange(ys.min(), ys.max() + 2, 2))
print("horizontal-surface height histogram (mm, count):")
for k in np.argsort(h)[::-1][:8]: print("  ", round(e[k], 1), h[k])
np.savez(out, P=P, N=N)
