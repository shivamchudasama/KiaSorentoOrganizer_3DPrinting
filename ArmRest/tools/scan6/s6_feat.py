import numpy as np
d = np.load("s6_al.npz"); Q = d["P"].copy(); N = d["N"]; Q[:, 0] += 51; Q[:, 1] += 51
def pct(a, q): return np.percentile(a, q) if len(a) else np.nan
for name, m in [("side +y crest", (np.abs(Q[:,0]) < 80) & (Q[:,1] > 75) & (Q[:,1] < 105)),
                ("side -y crest", (np.abs(Q[:,0]) < 80) & (Q[:,1] < -70) & (Q[:,1] > -105)),
                ("front lip crest", (np.abs(Q[:,1]) < 60) & (Q[:,0] > 105) & (Q[:,0] < 135)),
                ("console deck front", (np.abs(Q[:,1]) < 60) & (Q[:,0] > 150) & (Q[:,0] < 185))]:
    zs = Q[m, 2]; zs = zs[zs > 120]
    print(f"{name:20s} z max {zs.max():.1f}  99.5% {pct(zs,99.5):.1f}  median(deck) {np.median(zs):.1f}")
# end walls at heights: median x of points in middle |y|<50 band with |Nx| large
print("z_s   front_x   rear_x   length")
for z in range(60, 172, 10):
    b = (np.abs(Q[:,2]-z) < 2) & (np.abs(Q[:,1]) < 50) & (np.abs(N[:,0]) > 0.6)
    fr = Q[b & (Q[:,0] > 60) & (Q[:,0] < 135), 0]; rr = Q[b & (Q[:,0] < -60) & (Q[:,0] > -140), 0]
    if len(fr) > 20 and len(rr) > 20:
        print(f"{z:4d} {np.median(fr):8.1f} {np.median(rr):8.1f} {np.median(fr)-np.median(rr):8.1f}  n {len(fr)} {len(rr)}")
