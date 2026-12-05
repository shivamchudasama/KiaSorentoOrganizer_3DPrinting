"""Planted fault: the cavity checks must reject the cavity without its slot strips, a cavity
whose gaps were filled in, one without the tabs, and one whose tab slots or shelf were filled."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src/reference_bin_cavity"))
import build123d as bd  # noqa: E402
from cad import model  # noqa: E402
import sorento_armrest_bin_cavity as cav  # noqa: E402
import bin_geometry as bg  # noqa: E402


@model
def strip_check_fault():
    full = cav.cavity_solid() - bg.slot_strips()
    no_slots = cav.cavity_solid() - bg.strip_envelope(0.0, bg.STRIP_FIN_Z - 1, bg.STRIP_TOP_Z)
    # the old model's mistake: each pad solid from its face back, up to STRIP_TOP_Z (slots filled)
    _, _, left, right = bg.walls(bg.THROAT_Z)
    filled = [bg._ruled(lambda x, a=a: [(-25, bg.strip_shelf_z(x) - 2), (a, bg.strip_shelf_z(x) - 2),
                                         (a, bg.STRIP_TOP_Z), (-25, bg.STRIP_TOP_Z)],
                        x0, x1, side, face)
              for side, face in ((-1, left), (1, right))
              for x0, x1, a in ((10.0, 37.0, 2.0), (46.0, 92.0, 2.0))]
    slots_filled = full - bg._union(filled)
    saved = bg.STRIP_TABS
    bg.STRIP_TABS = ()
    try:
        no_tabs = cav.cavity_solid() - bg.slot_strips()
    finally:
        bg.STRIP_TABS = saved
    for name, body, grow in [("cavity without tabs", no_tabs, 0.0),
                             ("cavity with tab slots and shelf filled", slots_filled, 0.0),
                             ("cavity without strips", cav.cavity_solid(), 0.0),
                             ("envelope without strips", cav.cavity_solid(grow=-1.5, floor_z=1.5), -1.5),
                             ("cavity with gaps filled", no_slots, 0.0),
                             ("cavity with strips", full, 0.0)]:
        try:
            cav.check_strips(body, grow)
            print(f"CHECK {name}: passes")
        except AssertionError as e:
            print(f"CHECK {name}: rejected ({e})")
    print(f"VOLUME cavity {cav.cavity_solid().volume / 1e6:.4f} L -> with strips {full.volume / 1e6:.4f} L")
    return bd.Box(1, 1, 1)


if __name__ == "__main__":
    strip_check_fault()
