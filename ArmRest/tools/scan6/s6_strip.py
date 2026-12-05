import numpy as np
d = np.load("s6_al.npz"); Q = d["P"].copy(); N = d["N"]; Q[:, 0] += 51; Q[:, 1] += 51
s, x0, zc = 1.10, 3.9, 175.5
Xm = -(Q[:, 0] - x0) * s; Ym = -(Q[:, 1]) * s; Zm = 194 - (zc - Q[:, 2]) * s
wall = np.abs(N[:, 1]) > 0.5
def inner(sd, xl, xh, zl, zh):
    m = wall & (Zm > zl) & (Zm < zh) & (Xm > xl) & (Xm < xh) & (sd * Ym > 70) & (sd * Ym < 115)
    return np.percentile(sd * Ym[m], 10) if m.sum() > 15 else np.nan
print("flare = |Y|(Z186-191) - |Y|(Z165-170), per 10 mm X band   (+Y driver | -Y passenger)")
for xl in range(-130, 135, 10):
    a = [inner(sd, xl, xl + 10, 186, 191) - inner(sd, xl, xl + 10, 165, 170) for sd in (1, -1)]
    print(f"X {xl:5d}..{xl+10:4d}: {a[0]:+5.1f} | {a[1]:+5.1f}")
print("\n|Y| vs Z in the strip zone X 20..110 and front zone X -110..-20")
for z in range(160, 198, 2):
    print(z, " ".join(f"{inner(sd, xl, xh, z - 1, z + 1):6.1f}" for (xl, xh) in [(20, 110), (-110, -20)] for sd in (1, -1)))
