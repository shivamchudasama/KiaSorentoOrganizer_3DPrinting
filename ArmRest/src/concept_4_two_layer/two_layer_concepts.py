"""Five two-layer concepts for the armrest bin: proposals to choose from, not print-ready designs.

Each pairs a lower tray standing on the felt with a half-length upper tray hanging from the
slotted strips along the rear half (its rim on the strips' shelf, the tabs in notches, as in
concept 1), and a lower tray under it. Built with the same fitting helpers as the designs
(`bin_geometry.fit_box`, `strip_relief`, `ledge_block`), so the sizes are real, but the
dividers are plain slabs (no inside fillets) and nothing is checked for printing.

  A  photo layout     lower as `lower_tray` (4 bays), upper: one front bay, two rear bays
  B  stepped tower    lower tall at the front (two deep bays, bottles/umbrella), low under the
                      upper at the rear; upper in three lanes
  C  grid + phone     lower in a 3 x 2 grid; upper with a phone slot and a key bay
  D  carry caddy      lower with a centre handle over its front half; shallow upper with coin tubes
  E  cup carrier      lower holds three removable cups at the front; upper with a cable notch

Frame: the bin's (Z = 0 on the felt, XY on the throat's centre, -X front, +Y the car's right).
Models: `concept_<a-e>_in_bin` (seated, in the bin cut along the centre line) and
`concept_<a-e>_exploded` (no bin, the upper tray lifted out).
"""

import math
import sys
from pathlib import Path

import build123d as bd
from cad import model

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "reference_bin_cavity"))
import bin_geometry as bg  # noqa: E402

CLEAR, WALL, FLOOR, DIV = 1.5, 2.0, 2.0, 2.0
RADIUS, CHAMFER = 8.0, 3.0
UPPER_TOP = 194.0           # bin height of the upper tray's rim (as concept 1)
UPPER_FRONT_X = 2.0         # its front wall, just ahead of the strips (X 6)
LEDGE_GAP = 0.3
BIG = 400.0
TANS = tuple(math.tan(math.radians(a)) for a in (5.0, 17.0, 2.0, 2.0))
LIFT = 120.0                # the upper tray's lift in the exploded views
LOWER_COLOR, UPPER_COLOR, CUP_COLOR = "#474B52", "#D2762E", "#4F86B8"
SHELL_COLOR = "#C9CED6"


def box_between(x, y, z):
    x, y, z = sorted(x), sorted(y), sorted(z)
    return bd.Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * bd.Box(
        x[1] - x[0], y[1] - y[0], z[1] - z[0])


def fitted(z0, z1):
    return bg.DraftedBox(*bg.fit_box(z0, z1, TANS, CLEAR), z_ref=z1, tans=TANS, radius=RADIUS)


def merge(body, extras, label, color):
    """Fuse the extras onto the body one by one; a part that will not fuse stays a sibling."""
    loose = []
    for e in extras:
        if e is None or not e.solids():
            continue
        try:
            fused = body.fuse(e).clean()
            if len(fused.solids()) == 1:
                body = fused.solids()[0]
                continue
        except Exception:
            pass
        loose.append(e)
    body.color = color
    if not loose:
        body.label = label
        return body
    for e in loose:
        e.color = color
    return bd.Compound(children=[body, *loose], label=label)


def slabs(lines, clip, z0, z1):
    """Dividers: ("x", x, y0, y1[, top]) stands across the tray at x, ("y", y, x0, x1[, top])
    along it at y, clipped to the middle of the walls."""
    out = []
    for kind, c, a, b, *top in lines:
        zt = top[0] if top else z1
        span = (c - DIV / 2, c + DIV / 2)
        s = box_between(span, (a, b), (z0, zt)) if kind == "x" else box_between((a, b), span, (z0, zt))
        out.append(s & clip)
    return out


# ---------------------------------------------------------------- the two layers
def lower(z_top, lines, step=None):
    """A drafted tub on the felt up to bin height z_top, its foot chamfered at 45 deg. `step`
    (x, z) cuts it down to z behind x (the part under the upper tray)."""
    box = fitted(0.0, z_top)
    inset = CHAMFER * (0.98 - max(TANS))
    outer = bd.loft([box.section(0.0, inset), box.section(CHAMFER), box.section(z_top)], ruled=True)
    body = (outer - box.loft(FLOOR, z_top + 2, WALL)).solids()[0]
    if step:
        x, z = step
        body = (body - box_between((x, BIG), (-BIG, BIG), (z, z_top + 5))).solids()[0]
    clip = box.loft(FLOOR - 0.5, z_top, WALL / 2)
    return box, merge(body, slabs(lines, clip, FLOOR - 0.5, z_top - 2.0), "lower_tray", LOWER_COLOR)


def upper_shell(z_bot):
    """The half-length upper tray: a tub from z_bot along the rear half, its side walls stepped
    in past the strips, its rim on their shelf with the tabs in notches (bg.ledge_block)."""
    fit = fitted(z_bot, bg.THROAT_Z)
    _, xr, yl, yr = fit.top
    ub = bg.DraftedBox(UPPER_FRONT_X, xr, yl, yr, bg.THROAT_Z, (0.0,) + TANS[1:], RADIUS)

    def relief(w):
        return bg.strip_relief(CLEAR, z_bot - 2, UPPER_TOP + 4, tan=TANS[2], z_ref=UPPER_TOP, wall=w)

    behind = box_between((UPPER_FRONT_X, BIG), (-BIG, BIG), (0.0, 300.0))
    clip = bg.cavity_loft(bg.THROAT_Z - 1, bg.band_clip_z(UPPER_TOP), grow=-(CLEAR - 0.02), extend=40)
    band = ub.flare(bg.THROAT_Z, UPPER_TOP) & clip
    outer = ((ub.loft(z_bot, bg.THROAT_Z) + band - relief(0.0)) & behind).solids()[0]
    rim = bg.ledge_block(LEDGE_GAP, CLEAR, UPPER_TOP, rear=CLEAR - 0.02) & behind
    outer = outer.fuse(rim).clean()
    inner = ub.loft(z_bot + FLOOR, UPPER_TOP + 2, WALL) - relief(WALL)
    body = (outer - inner - bg.strip_tab_notches(LEDGE_GAP, UPPER_TOP)).solids()[0]
    mid = (ub.loft(z_bot + FLOOR - 0.5, UPPER_TOP, WALL / 2) - relief(WALL / 2)) & behind
    return ub, body, mid


def upper(z_bot, lines, extras=(), cuts=()):
    ub, body, mid = upper_shell(z_bot)
    for c in cuts:
        body = (body - c).solids()[0]
    return merge(body, slabs(lines, mid, z_bot + FLOOR - 0.5, UPPER_TOP - 3.0) + list(extras),
                 "upper_tray", UPPER_COLOR)


def tube(x, y, z0, z1, r, wall=1.6):
    up = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
    return bd.Pos(x, y, z0) * (bd.Cylinder(r + wall, z1 - z0, align=up)
                               - bd.Pos(0, 0, 1.5) * bd.Cylinder(r, z1 - z0, align=up))


# ---------------------------------------------------------------- the five concepts
def concept_a():
    _, lo = lower(120.0, [("y", 24.8, -BIG, BIG), ("x", -1.8, -BIG, 24.8), ("y", -28.5, -BIG, -1.8)])
    up = upper(124.0, [("x", 50.0, -BIG, BIG), ("y", 0.0, 50.0, BIG)])
    return [lo, up]


def concept_b():
    _, lo = lower(165.0, [("x", -2.0, -BIG, BIG, 165.0), ("y", 0.0, -BIG, -2.0),
                          ("y", 0.0, -2.0, BIG, 116.0)], step=(-1.0, 118.0))
    up = upper(122.0, [("y", -28.0, -BIG, BIG), ("y", 28.0, -BIG, BIG)])
    return [lo, up]


def concept_c():
    _, lo = lower(100.0, [("y", 0.0, -BIG, BIG), ("x", -45.0, -BIG, BIG), ("x", 12.0, -BIG, BIG)])
    up = upper(108.0, [("y", -22.0, -BIG, BIG), ("y", -6.0, -BIG, BIG), ("x", 62.0, -6.0, BIG)])
    return [lo, up]


def concept_d():
    box, lo = lower(115.0, [("y", 0.0, -BIG, BIG), ("x", 10.0, 0.0, BIG), ("x", -45.0, -BIG, 0.0)])
    # the handle: the centre divider carried up over the front half, a hand hole through it
    handle = box_between((-92.0, -12.0), (-DIV / 2, DIV / 2), (110.0, 152.0))
    top = handle.edges().filter_by(bd.Axis.Y).group_by(bd.Axis.Z)[-1]
    handle = handle.fillet(12.0, top)
    hole = bd.Pos(-52.0, 0, 136.0) * bd.Rot(90, 0, 0) * bd.extrude(bd.SlotOverall(48, 18).face(), 10, both=True)
    lo = merge(lo, [handle - hole], "lower_tray", LOWER_COLOR)
    z_bot = 150.0
    coins = [tube(x, 45.0, z_bot + FLOOR - 0.5, z_bot + 22.0, r)
             for x, r in ((24.0, 12.0), (52.0, 13.0), (82.0, 14.5))]
    up = upper(z_bot, [("y", 18.0, -BIG, BIG)], extras=coins)
    return [lo, up]


def concept_e():
    _, lo = lower(110.0, [("x", -22.0, -BIG, BIG), ("y", 0.0, -22.0, BIG)])
    cups = [tube(-63.0, y, FLOOR + 0.5, 104.0, 23.0) for y in (-54.0, 0.0, 54.0)]
    cup_set = bd.Compound(children=cups, label="cups")
    cup_set.color = CUP_COLOR
    for c in cups:
        c.color = CUP_COLOR
    notch = box_between((UPPER_FRONT_X - 5, UPPER_FRONT_X + 5), (-12.0, 12.0), (176.0, 200.0))
    notch = notch.fillet(8.0, notch.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0])
    up = upper(135.0, [("y", 0.0, -BIG, BIG)], cuts=[notch])
    return [lo, cup_set, up]


CONCEPTS = {"a": concept_a, "b": concept_b, "c": concept_c, "d": concept_d, "e": concept_e}


def half_shell():
    import sorento_armrest_bin_cavity as cav
    shell = cav.bin_shell().shape & (bd.Pos(0, 200, 100) * bd.Box(600, 400, 400))
    shell.label, shell.color = "bin_shell_half", SHELL_COLOR
    return shell


def in_bin(key):
    return bd.Compound(children=[*CONCEPTS[key](), half_shell()], label=f"concept_{key}_in_bin")


def exploded(key):
    parts = []
    for p in CONCEPTS[key]():
        lift = LIFT if p.label == "upper_tray" else 60.0 if p.label == "cups" else 0.0
        moved = bd.Pos(0, 0, lift) * p
        moved.label, moved.color = p.label, p.color
        parts.append(moved)
    return bd.Compound(children=parts, label=f"concept_{key}_exploded")


@model
def concept_a_in_bin():
    return in_bin("a")


@model
def concept_b_in_bin():
    return in_bin("b")


@model
def concept_c_in_bin():
    return in_bin("c")


@model
def concept_d_in_bin():
    return in_bin("d")


@model
def concept_e_in_bin():
    return in_bin("e")


@model
def concept_a_exploded():
    return exploded("a")


@model
def concept_b_exploded():
    return exploded("b")


@model
def concept_c_exploded():
    return exploded("c")


@model
def concept_d_exploded():
    return exploded("d")


@model
def concept_e_exploded():
    return exploded("e")


if __name__ == "__main__":
    for k in sys.argv[1:] or CONCEPTS:
        globals()[f"concept_{k}_in_bin"]()
        globals()[f"concept_{k}_exploded"]()
