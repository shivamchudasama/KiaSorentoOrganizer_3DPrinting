"""Printable test gauges for the scanned bin cavity: print them, drop them in the car's bin, and
see whether the cavity model (`sorento_armrest_bin_cavity.py`) is right before the designs are
resized to it.

Each gauge is a short band of the modelled cavity cut at one of the measured heights (25, 105,
145 and 175 mm above the felt), as a stiff ring with two cross ribs. Its outer face *is* the
modelled wall surface over that band. Every wall leans outward going up, so a ring lowered into
the bin slides down until its outer face meets the walls. If the model is right it stops level,
with its underside at its labelled height, touching all four walls along the whole band.

    stops higher than labelled  -> the bin is smaller there than modelled
    drops lower than labelled   -> the bin is larger there
    tilts / one end or side gaps -> the shape (draft, plan taper) is off at that end or side

How to read a seated ring, and what each millimetre of height means in length and width:
`docs/measurements.md`, section 8.

Printed flat, as modelled (Z = 0 on the bed, top face up, text up, '<' points to the car's
front). PETG or PLA, 0.2 mm layers, no supports. Footprints up to 251 x 191 mm (Z175 ring's
top), so a 256 mm bed.
Check: cad model dfm "$ID" --process printing --build-volume 256x256x256
"""

import build123d as bd
from cad import model

import bin_geometry as bg
import sorento_armrest_bin_cavity as cav

# ---------------------------------------------------------------- parameters
GAUGE_HEIGHT = model.param("gauge_height", 8.0, min=4, max=20, unit="mm")
GAUGE_WALL = model.param("gauge_wall", 2.4, min=1.2, max=5, unit="mm")
# 0 = exactly the modelled cavity. A positive value shrinks every gauge face by that much,
# e.g. to cancel a printer that prints outer walls oversize.
GAUGE_CLEARANCE = model.param("gauge_clearance", 0.0, min=-1, max=3, unit="mm")

STRIP_RELIEF = 1.0             # clearance from the slotted strips' pads and fins (Z175 ring)
RIB_WIDTH = 2.4
LABEL_SIZE = (78.0, 34.0)      # label box at the rib crossing, outer
LABEL_FLOOR = 1.6              # floor the text stands on
TEXT_RAISE = 1.0               # embossed text height
GAUGE_COLOR = "#E67E22"

SEAT_HEIGHTS = (25.0, 105.0, 145.0, 175.0)   # measured rows of cav.SECTIONS


def slab(z0, z1):
    return bd.Pos(0, 0, (z0 + z1) / 2) * bd.Box(1000, 1000, z1 - z0)


def seat_length(seat_z):
    row = next(r for r in cav.SECTIONS if r[0] == seat_z)
    return row[2] - row[1]


def label(seat_z):
    """Label box (walls the ribs' height, open top) with embossed text on its floor."""
    lw, ld = LABEL_SIZE
    box = bd.extrude(bd.RectangleRounded(lw, ld, 3), amount=GAUGE_HEIGHT)
    pocket = bd.Pos(0, 0, LABEL_FLOOR) * bd.extrude(
        bd.RectangleRounded(lw - 2 * RIB_WIDTH, ld - 2 * RIB_WIDTH, 1.5), amount=GAUGE_HEIGHT)
    # Bold and >= 8 mm, so every stroke is two 0.4 mm beads wide.
    lines = [(f"Z {seat_z:.0f}", 12.0, 5.5), ("< FRONT", 8.0, -8.0)]
    text = None
    for s, size, y in lines:
        glyphs = bd.Text(s, font_size=size, font_style=bd.FontStyle.BOLD)
        t = bd.Pos(0, y, LABEL_FLOOR) * bd.extrude(glyphs, amount=TEXT_RAISE)
        text = t if text is None else text + t
    return box - pocket + text, pocket


def gauge_body(seat_z):
    """The gauge in the bin frame: underside at seat_z, where it should come to rest."""
    top = seat_z + GAUGE_HEIGHT
    band = slab(seat_z, top)
    outer = cav.cavity_solid(grow=-GAUGE_CLEARANCE) & band
    inner = cav.cavity_solid(grow=-(GAUGE_CLEARANCE + GAUGE_WALL)) & slab(seat_z - 1, top + 1)
    if top > bg.STRIP_FIN_Z - STRIP_RELIEF:
        # The band reaches the slotted strips (fins from 176.5, pad bevels from 177.6), which stand
        # 2.9-4.5 mm into the bin along the rear half of both side walls; a ring lowered from above must
        # pass them. There the ring's side walls step in to clear the strips' upright envelope,
        # keeping their thickness, and do not touch the bin.
        clr = GAUGE_CLEARANCE + STRIP_RELIEF
        outer = outer - bg.strip_envelope(clr, seat_z - 1, top + 1)
        inner = inner - bg.strip_envelope(clr + GAUGE_WALL, seat_z - 2, top + 2)
    ribs = (bd.Pos(0, 0, seat_z + GAUGE_HEIGHT / 2) * bd.Box(600, RIB_WIDTH, GAUGE_HEIGHT)
            + bd.Pos(0, 0, seat_z + GAUGE_HEIGHT / 2) * bd.Box(RIB_WIDTH, 600, GAUGE_HEIGHT))
    lab, pocket = label(seat_z)
    lab, pocket = bd.Pos(0, 0, seat_z) * lab, bd.Pos(0, 0, seat_z) * pocket
    body = (outer - inner) + ((ribs - pocket) & outer) + lab
    return body


def gauge(seat_z):
    body = gauge_body(seat_z)
    solids = body.solids()
    assert len(solids) == 1, f"gauge Z{seat_z}: {len(solids)} solids"
    body = bd.Pos(0, 0, -seat_z) * solids[0]
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 1e-4 and abs(bb.max.Z - GAUGE_HEIGHT) < 1e-4, bb
    # Underside length equals the measured length at the seat height (less any clearance).
    under = bd.Compound([f for f in body.faces() if abs(f.center().Z) < 1e-6]).bounding_box()
    want = seat_length(seat_z) - 2 * GAUGE_CLEARANCE
    assert abs(under.size.X - want) < 0.05, (seat_z, under.size.X, want)
    from bd_materials import plastics
    from bd_materials.processes import fdm
    body.material = plastics.petg(process=fdm(layer_height_mm=0.2))
    body.color = GAUGE_COLOR
    body.label = f"cavity_gauge_z{seat_z:.0f}"
    return body


# ---------------------------------------------------------------- models
@model
def cavity_gauge_z25():
    """Floor gauge: 188.1 long; should rest 25 mm above the felt."""
    return gauge(25.0)


@model
def cavity_gauge_z105():
    """Mid-depth gauge: 218.9 long; should rest 105 mm above the felt."""
    return gauge(105.0)


@model
def cavity_gauge_z145():
    """Design-depth gauge (the concepts' tubs reach 122-129): 234.6 long; rests at 145."""
    return gauge(145.0)


@model
def cavity_gauge_z175():
    """Throat gauge: 246.7 long, 185-192 wide; should rest 175 above the felt, its top 9.5 mm
    below the rim's lowest point (the front lip). Along the rear half its sides step in to pass
    the slotted strips, so there it touches only the end walls and the front half's sides."""
    return gauge(175.0)


@model
def cavity_gauges_in_bin():
    """All four gauges where they should come to rest, in the bin shell (half cut away)."""
    shell = cav.bin_shell().shape & (bd.Pos(0, 500, 0) * bd.Box(1000, 1000, 1000))
    shell.label = "bin_shell_half"
    shell.color = cav.SHELL_COLOR
    parts = [shell]
    for m, z in zip((cavity_gauge_z25, cavity_gauge_z105, cavity_gauge_z145, cavity_gauge_z175),
                    SEAT_HEIGHTS):
        g = bd.Pos(0, 0, z) * m().shape
        g.label = f"cavity_gauge_z{z:.0f}"
        g.color = GAUGE_COLOR
        parts.append(g)
    return bd.Compound(children=parts, label="cavity_gauges_in_bin")


if __name__ == "__main__":
    cavity_gauge_z25()
    cavity_gauge_z105()
    cavity_gauge_z145()
    cavity_gauge_z175()
    cavity_gauges_in_bin()
