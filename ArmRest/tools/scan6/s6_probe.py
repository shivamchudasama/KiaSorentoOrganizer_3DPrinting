"""Project a probe grid lying in the plane X = const (model frame) next to one side wall into a photo.
usage: s6_probe.py S6 IMG side X out.jpg [pad]   (side +1 = +Y driver, -1 = -Y passenger)"""
import sys, json, numpy as np
from pillow_heif import register_heif_opener
from PIL import Image, ImageDraw, ImageFont, ImageOps
register_heif_opener()
S6, img, side, Xp, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
pad = int(sys.argv[6]) if len(sys.argv) > 6 else 250
XM = 14.3
SC = [(0.0,-74.8,99.6,-89.8,-89.8,85.3,90.4),(25.0,-82.6,101.4,-90.0,-90.0,85.4,90.7),(65.0,-94.9,104.9,-90.3,-91.2,85.6,91.6),
 (105.0,-107.1,109.0,-91.2,-92.1,85.9,93.0),(145.0,-119.7,112.7,-92.8,-93.3,87.0,93.8),(175.0,-129.8,114.7,-94.2,-94.9,88.2,94.1),
 (185.0,-137.0,115.9,-94.5,-95.3,88.5,94.7),(194.0,-143.9,118.6,-100.5,-99.7,93.4,99.2)]
th = SC[5]; CX = (th[1]+th[2])/2
def half_w(X, Z):
    for a, b in zip(SC, SC[1:]):
        if Z <= b[0]:
            t = (Z-a[0])/(b[0]-a[0]); r = [p+(q-p)*t for p, q in zip(a, b)]; break
    else: r = SC[-1]
    z, rear, front, lr, lf, rr, rf = r
    hr, hf = (rr-lr)/2, (rf-lf)/2
    xs = -X + CX  # model X -> scan x
    return hr + (hf-hr)*(xs-(XM-70))/140
s, x0, zc, yc = 1.10, 3.9, 175.5, 0.0
def model_to_raw(Xm, Ym, Zm, al_inv):
    qx = -Xm/s + x0 - 51; qy = -(Ym - yc)/s - 51; qz = zc - (194 - Zm)/s
    return al_inv(np.c_[qx, qy, qz])
# rebuild raw<-aligned mapping by least squares between saved arrays
A = np.load("s6_al.npz")["P"][::50]; Rw = np.load("s6_raw.npz")["P"][::50]
Ah = np.c_[A, np.ones(len(A))]; T, *_ = np.linalg.lstsq(Ah, Rw, rcond=None)
inv = lambda q: np.c_[q, np.ones(len(q))] @ T
poses = {p["filename"]: p["pose"] for p in json.load(open(S6 + "/poses.json"))["filePoses"]}
M = np.array([[poses[img + ".HEIC"][f"m{r}{c}"] for c in range(1, 5)] for r in range(1, 5)])
R, C = M[:3, :3], M[3, :3] * 1000
f = 24 / 43.27 * 5040; W, H = 4032, 3024
def proj(p):
    dd = p - C; xc, ycc, zz = dd @ R[0], dd @ R[1], dd @ R[2]
    return H - (H/2 - f*ycc/-zz), W/2 + f*xc/-zz, zz
im = Image.open(f"{S6}/{img}.HEIC").convert("RGB")
im = ImageOps.autocontrast(Image.eval(im, lambda v: int(255 * (v/255) ** 0.45)), cutoff=1)
dr = ImageDraw.Draw(im); font = ImageFont.load_default(size=26)
cols = {-5: (255,255,255), 0: (255,0,0), 5: (255,160,0), 10: (255,255,0), 15: (0,255,0), 20: (0,255,255), 25: (0,120,255), 30: (255,0,255)}
U = []
for d, col in cols.items():
    for Z in range(170, 197, 2):
        Ym = side * (half_w(Xp, Z) - d)
        u, v, zz = proj(model_to_raw(np.array([Xp]), np.array([Ym]), np.array([Z]), inv))
        if zz[0] > -50: continue
        r = 9 if Z % 10 == 0 else 5
        dr.ellipse([u[0]-r, v[0]-r, u[0]+r, v[0]+r], outline=col, width=3); U.append((u[0], v[0]))
        if Z % 10 == 0 and d in (0, 20): dr.text((u[0]+12, v[0]-12), f"Z{Z} d{d}", fill=col, font=font)
U = np.array(U); print(img, "grid px bbox", U.min(0).round(), U.max(0).round())
lo = np.maximum(U.min(0) - pad, 0); hi = np.minimum(U.max(0) + pad, [3024, 4032])
c = im.crop((*lo.astype(int), *hi.astype(int))); c.thumbnail((1400, 1400)); c.save(out, quality=90)
