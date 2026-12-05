"""Planted-fault test of check_step: the cavity lofted straight through the table rows (the step
smeared into a slope between rows 185 and 188, as before 2026-12-05's step model) must fail it;
the real cavity must pass."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src/reference_bin_cavity"))
import build123d as bd  # noqa: E402,F401
import bin_geometry as bg  # noqa: E402
import sorento_armrest_bin_cavity as cav  # noqa: E402

cav.check_step(cav.cavity_solid())
print("stepped cavity: passes")
smeared = cav.loft_sections(bg.SECTIONS, rim_rows=bg.rim_rows(bg.CREST_TOP_Z + 2)) & bg.under_crest()
try:
    cav.check_step(smeared)
    print("smeared cavity: NOT caught")
except AssertionError as e:
    print(f"smeared cavity: caught ({e})")
