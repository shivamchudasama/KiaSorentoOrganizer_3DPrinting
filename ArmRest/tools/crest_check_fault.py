"""Planted-fault test of check_crest: a cavity cut flat at RIM_Z, and one without the rear ledge,
must each fail it; the real cavity must pass."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src/reference_bin_cavity"))
import build123d as bd  # noqa: E402
import bin_geometry as bg  # noqa: E402
import sorento_armrest_bin_cavity as cav  # noqa: E402

full = cav.cavity_solid()
flat = full & (bd.Pos(0, 0, bg.RIM_Z / 2) * bd.Box(400, 300, bg.RIM_Z))
no_ledge = full - bd.Pos(bg.LEDGE_X + 50 - 3.5, 0, 197) * bd.Box(100, 300, 10)
cav.check_crest(full)
print("full cavity: passes")
for name, body in (("flat at RIM_Z", flat), ("no rear ledge", no_ledge)):
    try:
        cav.check_crest(body)
        print(f"{name}: NOT caught")
    except AssertionError as e:
        print(f"{name}: caught ({e})")
