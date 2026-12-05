import sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
d = np.load(sys.argv[1]); P, N = d["P"], d["N"]
# floor plane fit on near-horizontal pts in 14..26 band
m = (np.abs(N[:, 1]) > 0.95) & (P[:, 1] > 14) & (P[:, 1] < 26)
A = np.c_[P[m, 0], P[m, 2], np.ones(m.sum())]
coef, *_ = np.linalg.lstsq(A, P[m, 1], rcond=None)
res = P[m, 1] - A @ coef
print("floor fit: slope x,z", coef[:2].round(4), "c", coef[2].round(2), "resid std", res.std().round(2), "n", m.sum())
# refit robustly
k = np.abs(res) < 2.5
coef, *_ = np.linalg.lstsq(A[k], P[m, 1][k], rcond=None); print("refit", coef.round(4), (P[m,1][k]-A[k]@coef).std().round(2))
nz = np.array([-coef[0], 1.0, -coef[1]]); nz /= np.linalg.norm(nz)
print("tilt deg", np.degrees(np.arccos(nz[1])).round(2))
# rotate so floor normal -> +Z, height from floor
ref = np.array([1.0, 0, 0]); ex = ref - nz * (ref @ nz); ex /= np.linalg.norm(ex); ey = np.cross(nz, ex)
h0 = coef[2]  # floor at x=z=0
Q = np.c_[P @ ex, P @ ey, (P[:, 1] - (coef[0] * P[:, 0] + coef[1] * P[:, 2] + coef[2])) * nz[1]]
NQ = np.c_[N @ ex, N @ ey, N @ nz]
# plan orientation: azimuth of wall normals in 40..150 band, mod 90
w = (np.abs(NQ[:, 2]) < 0.3) & (Q[:, 2] > 40) & (Q[:, 2] < 150)
az = np.degrees(np.arctan2(NQ[w, 1], NQ[w, 0])) % 90
h, e = np.histogram(az, bins=180, range=(0, 90)); th = e[np.argmax(h)] + 0.25
# refine: circular mean around peak
dd = ((az - th + 45) % 90) - 45; th = th + np.mean(dd[np.abs(dd) < 3])
print("plan rotation deg", round(th, 2))
c, s = np.cos(np.radians(-th)), np.sin(np.radians(-th))
R = np.array([[c, -s], [s, c]])
Q[:, :2] = Q[:, :2] @ R.T; NQ[:, :2] = NQ[:, :2] @ R.T
np.savez(sys.argv[2], P=Q, N=NQ)
fig, ax = plt.subplots(2, 3, figsize=(18, 12))
for a_, (z0, z1) in zip(ax.flat, [(20, 30), (100, 110), (170, 176), (180, 186), (188, 194), (196, 215)]):
    b = (Q[:, 2] > z0) & (Q[:, 2] < z1)
    a_.scatter(Q[b, 0], Q[b, 1], s=0.2, c=Q[b, 2], cmap="viridis"); a_.set_aspect("equal"); a_.set_title(f"z {z0}-{z1}"); a_.grid(True)
plt.tight_layout(); plt.savefig(sys.argv[3], dpi=60)
fig, ax = plt.subplots(1, 2, figsize=(18, 8))
b = np.abs(Q[:, 1] - np.median(Q[(Q[:,2]>20)&(Q[:,2]<40),1])) < 5
ax[0].scatter(Q[b, 0], Q[b, 2], s=0.3); ax[0].set_aspect("equal"); ax[0].grid(True); ax[0].set_title("XZ at mid Y")
b = np.abs(Q[:, 0] - np.median(Q[(Q[:,2]>20)&(Q[:,2]<40),0])) < 5
ax[1].scatter(Q[b, 1], Q[b, 2], s=0.3); ax[1].set_aspect("equal"); ax[1].grid(True); ax[1].set_title("YZ at mid X")
plt.tight_layout(); plt.savefig(sys.argv[4], dpi=60)
