"""Fit check: each design's parts, seated at their modelled height in the scanned bin.

The bin is the reference cavity model (`sorento_armrest_bin_cavity.cavity_body`: wall step,
rear ledge, crest) with the slotted strips, everything outside it standing to the rim crest
(the deck beyond it is not measured and taken as no higher). For each part:
- in walls: overlap with it as seated (must be 0); planted: the part 2.5 mm back, 1 mm down;
- in slot strips: overlap with the strips alone (part of the above, shown apart);
- way down: overlap with what lies under the strips (pads up to their shelf, tabs up to their
  tops), which the part would have run through on its way in from above (must be 0); planted:
  the part 2 mm toward +Y;
- seat: the part 0.1 mm lower, the area it then bears on, per ledge: the front wall's step,
  the front corners, the side walls' step (front half), the strips' shelf, the rear wall, and
  anywhere else (should be 0).
For c2 also the upper tray's margin over the rim under its swing, and the open tray planted
1.5 mm lower.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src/reference_bin_cavity"))

import build123d as bd  # noqa: E402
from cad import model  # noqa: E402

import bin_geometry as bg  # noqa: E402
import sorento_armrest_bin_cavity as cav  # noqa: E402

_REAL = []


def real_walls():
    """The reference cavity model's walls up to the rim crest (step, ledge, crest and the strips,
    cut at the crest), everything outside the cavity standing to the crest: the deck beyond it
    is not measured and taken as no higher."""
    if not _REAL:
        box = bd.Pos(0, 0, 100) * bd.Box(500, 400, 220)
        air = cav.cavity_body(z_top=bg.CREST_TOP_Z + 10.0, fillet=False)
        _REAL.append(((box & bg.under_crest()) - air) + (bg.slot_strips() & bg.under_crest()))
    return _REAL[0]

_SHADOW = []


def strip_shadow():
    """What lies under the strips, from the felt up: the pads' upright envelope up to their
    shelf, and each tab up to its top."""
    if not _SHADOW:
        pads = bg.strip_envelope(0.0, 0.0, bg.STRIP_TOP_Z) & bg._under(bg.strip_shelf_z, [], 0.0)
        tabs = []
        for side, face in bg._strip_faces(False):
            for a, b, d_face, d_back, top in bg.STRIP_TABS:
                prof = lambda x, df=d_face, db=d_back, t=top: [(db, 0.0), (df, 0.0), (df, t), (db, t)]
                tabs.append(bg._ruled(prof, a, b, side, face))
        _SHADOW.append(pads + bg._union(tabs))
    return _SHADOW[0]


REGIONS = {                     # name: (x range, |y| range)
    "front wall": ((-200, -112), (0, 80)), "front corners": ((-200, -112), (80, 200)),
    "side step": ((-112, 4), (60, 200)), "strip shelf": ((4, 200), (60, 200)),
    "rear wall": ((100, 200), (0, 60)),
}


def bearing(hit, dz):
    """Area of `hit` (the part dz lower, in the walls) per region, mm2."""
    out, total = {}, vol(hit) / dz
    if total == 0:
        return {}
    for name, ((x0, x1), (y0, y1)) in REGIONS.items():
        v = 0.0
        for sy in (1, -1):
            box = bd.Pos((x0 + x1) / 2, sy * (y0 + y1) / 2, 150) * bd.Box(x1 - x0, y1 - y0, 200)
            v += vol(hit & box)
        out[name] = v / dz
    out["elsewhere"] = total - sum(out.values())
    return out


def vol(shape):
    return sum(s.volume for s in shape.solids()) if shape is not None else 0.0


def report(name, part, z_base):
    seated = bd.Pos(0, 0, z_base) * part
    walls = real_walls()
    v_hit = vol(seated & walls)
    v_fault = vol(bd.Pos(2.5, 0, -1) * seated & walls)
    if name.startswith("open_"):            # planted: the swung tray 1.5 mm lower, under the crest
        print(f"FIT {name} planted 1.5 mm lower: {vol(bd.Pos(0, 0, -1.5) * seated & walls):.1f} mm3")
    v_strip = vol(seated & (bg.slot_strips() & bg.under_crest()))
    shadow = strip_shadow()
    v_pass = vol(seated & shadow)
    v_pass_fault = vol(bd.Pos(0, 2.0, 0) * seated & shadow)
    dz = 0.1
    area = bearing(bd.Pos(0, 0, -dz) * seated & walls, dz)
    seat = ", ".join(f"{k} {v:.0f}" for k, v in area.items() if abs(v) >= 0.5) or "none"
    print(f"FIT {name}: in walls {v_hit:.3f} mm3 (planted {v_fault:.0f}) | in slot strips {v_strip:.3f} mm3 | "
          f"way down {v_pass:.3f} mm3 (planted {v_pass_fault:.0f}) | 0.1 lower, bears on (mm2): {seat}")
    return seated


def load(design):
    if design == "c1":
        sys.path.insert(0, str(ROOT / "src/concept_1_drop_in_tray"))
        import sorento_armrest_organizer as m
        return m, [("armrest_tray", m.armrest_tray().shape, m.Z_BASE)]
    if design == "c2":
        sys.path.insert(0, str(ROOT / "src/concept_2_cantilever"))
        import sorento_cantilever_organizer as m
        print(f"FIT c2 swing: upper tray underside {m.Z_BASE + m.Z_SWING:.2f}, highest rim under "
              f"its swing {m.SWING_CREST_Z:.2f} (margin {m.Z_BASE + m.Z_SWING - m.SWING_CREST_Z:.2f})")
        parts = [(c.label, c, m.Z_BASE) for c in m.cantilever_assembly_closed().shape.children]
        parts += [("open_" + c.label, c, m.Z_BASE) for c in m.cantilever_assembly_open().shape.children
                  if c.label == "swing_out_upper_tray"]
        return m, parts
    if design == "c3":
        sys.path.insert(0, str(ROOT / "src/concept_3_bento"))
        import sorento_bento_caddy_organizer as m
        return m, [(c.label, c, m.Z_BASE) for c in m.bento_assembly().shape.children]
    if design == "c4":
        sys.path.insert(0, str(ROOT / "src/concept_4_two_layer"))
        import sorento_two_layer_organizer as m
        return m, [(c.label, c, m.Z_BASE) for c in m.two_layer_assembly().shape.children]
    raise ValueError(design)


def in_bin(design):
    m, parts = load(design)
    shown = []
    for name, part, z in parts:
        seated = report(name, part, z)
        seated.label = name
        shown.append(seated)
    half = real_walls() & (bd.Pos(0, 200, 0) * bd.Box(500, 400, 600))
    half.label, half.color = "bin_half", "#3A3D42"
    return bd.Compound(children=shown + [half], label=f"{design}_in_bin")


@model
def c1_in_bin():
    return in_bin("c1")


@model
def c2_in_bin():
    return in_bin("c2")


@model
def c3_in_bin():
    return in_bin("c3")


@model
def c4_in_bin():
    return in_bin("c4")


if __name__ == "__main__":
    for d in sys.argv[1:] or ["c1"]:
        globals()[f"{d}_in_bin"]()
