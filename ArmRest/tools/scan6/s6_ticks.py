"""Full-res crop of a side-wall strip with model-X ticks (every 10 mm) drawn at the rim crest."""
import sys, json, numpy as np
from pillow_heif import register_heif_opener
from PIL import Image, ImageDraw, ImageFont
register_heif_opener()
S6, img, side, box = sys.argv[1], sys.argv[2], int(sys.argv[3]), [int(v) for v in sys.argv[4].split(",")]
P = np.load("s6_raw.npz")["P"]; Q = np.load("s6_al.npz")["P"].copy(); Q[:, 0] += 51; Q[:, 1] += 51
s, x0, zc = 1.10, 3.9, 175.5
Xm = -(Q[:, 0] - x0) * s; Ym = -(Q[:, 1]) * s; Zm = 194 - (zc - Q[:, 2]) * s
poses = {p["filename"]: p["pose"] for p in json.load(open(S6 + "/poses.json"))["filePoses"]}
M = np.array([[poses[img + ".HEIC"][f"m{r}{c}"] for c in range(1, 5)] for r in range(1, 5)])
R, C = M[:3, :3], M[3, :3] * 1000
f = 24 / 43.27 * 5040; W, H = 4032, 3024
def proj(p):
    dd = p - C; xc, yc, zz = dd @ R[0], dd @ R[1], dd @ R[2]
    return H - (H / 2 - f * yc / -zz), W / 2 + f * xc / -zz
im = Image.open(f"{S6}/{img}.HEIC").convert("RGB"); dr = ImageDraw.Draw(im)
font = ImageFont.load_default(size=40)
for xt in range(-130, 131, 10):
    for zt, col in [(193, (255, 255, 0)), (184, (0, 255, 255)), (174, (255, 0, 255)), (164, (0, 255, 0))]:
        m = (np.abs(Xm - xt) < 1.5) & (np.abs(Zm - zt) < 2) & (np.sign(Ym) == side) & (np.abs(Ym) > 70) & (np.abs(Ym) < 115)
        if m.sum() < 3: continue
        # innermost surface (closest to centre line) of this wall
        q = P[m][np.argsort(np.abs(Ym[m]))[:max(3, m.sum() // 4)]].mean(0)
        u, v = proj(q[None])
        r = 14 if xt % 20 == 0 else 7
        dr.ellipse([u[0] - r, v[0] - r, u[0] + r, v[0] + r], outline=col, width=5)
        if xt % 20 == 0 and zt == 193: dr.text((u[0] + 20, v[0] - 20), str(xt), fill=col, font=font)
c = im.crop(box); c.thumbnail((1500, 1500)); c.save(sys.argv[5], quality=90)
