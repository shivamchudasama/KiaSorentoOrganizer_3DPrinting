"""Rim crest height (top of the bead) along both side walls and the front lip, and whether a
roll about X that equalises the side drafts also equalises the crests."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c_load import OUT
P = np.load(OUT + "dense.npy").astype(float)
def crest(P, label):
    X, Y, Z = P.T
    print(label)
    print("  X station:   " + " ".join(f"{x:6d}" for x in range(-110, 140, 20)))
    for side, sgn in (("left ", -1), ("right", 1)):
        out = []
        for x in range(-110, 140, 20):
            s = (np.abs(X - x) < 1.5) & (sgn * Y > 88) & (sgn * Y < 112) & (Z > 185) & (Z < 205)
            out.append(np.percentile(Z[s], 99.5) if s.sum() > 20 else np.nan)
        print(f"  {side} crest: " + " ".join(f"{v:6.1f}" for v in out))
    for y in (-60, -30, 0, 30, 60):
        s = (np.abs(Y - y) < 1.5) & (X < -115) & (X > -135) & (Z > 185) & (Z < 205)
        print(f"  front lip crest at Y={y:4d}: {np.percentile(Z[s], 99.5):.1f}" if s.sum() > 20 else f"  front Y={y}: -")
def drafts(P):
    X, Y, Z = P.T
    out = {}
    for side, sgn in (("left", -1), ("right", 1)):
        s = (np.abs(X) < 60) & (sgn * Y > 80) & (sgn * Y < 100) & (Z > 60) & (Z < 170)
        # innermost per (x, z) cell then line fit of |Y| vs Z
        c = np.polyfit(Z[s], sgn * Y[s], 1)
        out[side] = np.degrees(np.arctan(c[0]))
    return out
print("side drafts (Z 60-170, |X| < 60):", {k: round(v, 2) for k, v in drafts(P).items()})
crest(P, "as levelled on the floor:")
d = drafts(P); roll = np.radians((d["left"] - d["right"]) / 2)
# rotate about the X axis (through the throat centre at Z=0) by `roll` so that the drafts match
c, s = np.cos(roll), np.sin(roll)
Rx = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
for sg in (1, -1):
    Q = P @ (np.array([[1, 0, 0], [0, np.cos(sg * roll), -np.sin(sg * roll)], [0, np.sin(sg * roll), np.cos(sg * roll)]]).T)
    dd = drafts(Q)
    if abs(dd["left"] - dd["right"]) < 0.1: break
print(f"\nroll {np.degrees(sg * roll):.2f} deg -> drafts", {k: round(v, 2) for k, v in dd.items()})
crest(Q, "after the roll:")
fl = (np.abs(P[:, 2]) < 3) & (np.abs(P[:, 0]) < 70) & (np.abs(P[:, 1]) < 80)
for nm, A in (("before", P), ("after", Q)):
    f = A[fl]; cf = np.polyfit(f[:, 1], f[:, 2], 1)
    print(f"floor slope across (Y) {nm}: {np.degrees(np.arctan(cf[0])):.2f} deg")
