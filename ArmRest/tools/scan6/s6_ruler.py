import sys, json, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
S6 = sys.argv[1]; imgs = sys.argv[2:]
P = np.load("s6_raw.npz")["P"]; Q = np.load("s6_al.npz")["P"].copy(); Q[:, 0] += 51; Q[:, 1] += 51
s, x0, zc = 1.10, 3.9, 175.5
Xm = -(Q[:, 0] - x0) * s; Ym = -(Q[:, 1]) * s; Zm = 194 - (zc - Q[:, 2]) * s
sel = (np.abs(Q[:, 1]) > 60) & (np.abs(Q[:, 1]) < 110) & (Zm > 140) & (Zm < 200) & (np.abs(Xm) < 140)
poses = {p["filename"]: p["pose"] for p in json.load(open(S6 + "/poses.json"))["filePoses"]}
f = 24 / 43.27 * 5040; W, H = 4032, 3024
for img in imgs:
    M = np.array([[poses[img + ".HEIC"][f"m{r}{c}"] for c in range(1, 5)] for r in range(1, 5)])
    R, C = M[:3, :3], M[3, :3] * 1000
    dd = P[sel] - C; xc, yc, zc_ = dd @ R[0], dd @ R[1], dd @ R[2]; ok = zc_ < -50
    u = W / 2 + f * xc / -zc_; v = H / 2 - f * yc / -zc_
    up, vp = H - v, u
    im = np.asarray(Image.open(f"s6jpg/{img}.jpg")); k = im.shape[1] / 3024
    fig, ax = plt.subplots(1, 3, figsize=(27, 12))
    ax[0].imshow(im); ax[0].set_title(img)
    ax[1].imshow(im, alpha=0.6)
    band = (np.floor(Xm[sel] / 10) % 2 == 0)
    ax[1].scatter(up[ok] * k, vp[ok] * k, s=1, c=np.where(band[ok], "red", "cyan"), alpha=0.25)
    for xt in range(-120, 121, 20):
        m = ok & (np.abs(Xm[sel] - xt) < 1.5) & (Zm[sel] > 185)
        if m.sum(): 
            for side in (1, -1):
                mm = m & (np.sign(Ym[sel]) == side)
                if mm.sum(): ax[1].text(np.median(up[mm]) * k, np.median(vp[mm]) * k, str(xt), color="yellow", fontsize=12, weight="bold")
    ax[1].set_title("X model (10 mm bands; -X = front)")
    ax[2].imshow(im, alpha=0.6)
    zb = np.floor((194 - Zm[sel]) / 5).astype(int)
    ax[2].scatter(up[ok] * k, vp[ok] * k, s=1, c=zb[ok], cmap="tab10", vmin=-2, vmax=8, alpha=0.3)
    ax[2].set_title("depth below rim: tab10 colour per 5 mm (blue 0-5, orange 5-10, green 10-15, red 15-20, purple 20-25, brown 25-30, pink 30-35, grey 35-40)")
    for a_ in ax: a_.set_xlim(0, im.shape[1]); a_.set_ylim(im.shape[0], 0)
    plt.tight_layout(); plt.savefig(f"ruler_{img}.png", dpi=45); plt.close()
