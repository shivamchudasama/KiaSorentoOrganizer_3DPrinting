import sys, glob, os
from pillow_heif import register_heif_opener
from PIL import Image
register_heif_opener()
src, dst = sys.argv[1], sys.argv[2]
for f in sorted(glob.glob(os.path.join(src, "*.HEIC"))):
    im = Image.open(f)
    if len(sys.argv) < 4:
        print(os.path.basename(f), im.size, im.info.get("exif") is not None)
    im.thumbnail((1024, 1024))
    im.convert("RGB").save(os.path.join(dst, os.path.basename(f)[:-5] + ".jpg"), quality=85)
