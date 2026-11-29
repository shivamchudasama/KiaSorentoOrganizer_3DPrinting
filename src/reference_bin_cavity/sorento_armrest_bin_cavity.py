"""Reference model (not a printed part): the centre-armrest bin of the Kia Sorento 2026,
India spec (MQ4 facelift, RHD), as scanned on 2026-11-29.

Use it to size and check organizer designs: a part that fits inside `bin_cavity` fits the
car's bin, and `cad model interference` against `bin_shell` shows where a design hits it.

Source: five scans of 2026-11-29, combined. The shape comes from the TrueDepth depth frames
(`ArmRestScan_4/`). Lengths and widths at each height are set to the median of all the scans
that measure them reliably: the TrueDepth scan, two LiDAR meshes (`ArmRestScan_5/` at 5 mm and
`ArmRestScan_2/` at 11 mm) and two sets of raw LiDAR depth frames (`ArmRestScan_3/` and
`ArmRestScan_1/`, measured within single frames). They agree within about 3 mm. Method and
accuracy: `docs/measurements.md`, sections 5-6. Lid and factory tray are not modelled (lid
open, tray removed in every scan).

Frame (mm, +Z up), the same as the organizer designs:
  -X  front of the car (console buttons)                 +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  Z = 0 on the felt floor; X = Y = 0 at the centre of the throat (Z = 175), the narrowest
  section a drop-in part must pass. Every wall leans outward going up, so a part that fits
  inside the cavity can be lowered straight in.
"""

import build123d as bd
from cad import model

# ---------------------------------------------------------------- parameters
CORNER_RADIUS = model.param("corner_radius", 3.0, min=0.5, max=8, unit="mm")
FLOOR_FILLET = model.param("floor_fillet", 3.0, min=0, max=8, unit="mm")
SHELL_WALL = model.param("shell_wall", 3.0, min=1, max=6, unit="mm")
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0, max=5, unit="mm")

RIM_Z = 194.0          # side-wall tops; the front lip peaks at ~196
DECK_MARGIN = 20.0     # visual deck around the opening in bin_shell (not measured)

# ---------------------------------------------------------------- measured sections
# Inner wall positions in the scan frame: x forward, y = car's right, mm. The shape is the
# median of TrueDepth points per 5 mm height band. Side walls are measured at x = XM - 70
# ("_rear") and XM + 70 ("_front") and are straight lines between: the driver-side wall angles
# out ~2 deg toward the front. Then each row is moved to the five-scan median:
#   length: the front wall moves (-1.4 mm at the floor to +0.7 mm at Z = 145), because the
#     other four scans read the front wall at 5.7-7.6 deg, against TrueDepth's 4.5 deg;
#   width: every LiDAR scan reads 1.6-2.0 mm wider than TrueDepth up to Z = 145, so each side
#     wall sits 0.8-1.0 mm further out.
# From Z = 175 up, the meshes smooth the rim edge into the walls, so those rows keep TrueDepth's
# length and take the lower rows' +1.8 mm width instead. Z = 0 is extrapolated from 15-45 mm
# (the 3 mm floor fillet hides it). Z = 185 side values are smoothed; the Z = 194 rim edge is
# TrueDepth only.
XM = 14.3
SECTIONS = [
    # z,     rear,   front, left_rear, left_front, right_rear, right_front
    (0.0,   -74.8,   99.6,  -89.8,  -89.8,  85.3,  90.4),
    (25.0,  -82.6,  101.4,  -90.0,  -90.0,  85.4,  90.7),
    (65.0,  -94.9,  104.9,  -90.3,  -91.2,  85.6,  91.6),
    (105.0, -107.1, 109.0,  -91.2,  -92.1,  85.9,  93.0),
    (145.0, -119.7, 112.7,  -92.8,  -93.3,  87.0,  93.8),
    (175.0, -129.8, 114.7,  -94.2,  -94.9,  88.2,  94.1),
    (185.0, -137.0, 115.9,  -94.5,  -95.3,  88.5,  94.7),
    (RIM_Z, -143.9, 118.6, -100.5,  -99.7,  93.4,  99.2),   # top of the rounded rim edge
]
THROAT = next(s for s in SECTIONS if s[0] == 175.0)
CX = (THROAT[1] + THROAT[2]) / 2                 # throat centre, scan frame
CY = (THROAT[3] + THROAT[4] + THROAT[5] + THROAT[6]) / 4

CAVITY_COLOR = "#7FB3D5"
SHELL_COLOR = "#3A3D42"
ENVELOPE_COLOR = "#F5B041"


def to_model(x_fwd, y_right):
    """Scan frame -> model frame (-X front, +Y right, centred on the throat)."""
    return -(x_fwd - CX), y_right - CY


def section_points(row, grow=0.0):
    """Corner points of one measured section, grown outward by `grow` mm."""
    _, rear, front, lr, lf, rr, rf = row
    rear, front = rear - grow, front + grow

    def side(y_rear, y_front, x):
        return y_rear + (y_front - y_rear) * (x - (XM - 70)) / 140.0

    left = lambda x: side(lr, lf, x) - grow
    right = lambda x: side(rr, rf, x) + grow
    return [to_model(rear, left(rear)), to_model(front, left(front)),
            to_model(front, right(front)), to_model(rear, right(rear))]


def section_face(row, grow=0.0):
    z = row[0]
    pts = [(x, y, z) for x, y in section_points(row, grow)]
    wire = bd.FilletPolyline(*pts, radius=CORNER_RADIUS + max(grow, 0.0), close=True)
    return bd.Face(wire)


def loft_sections(rows, grow=0.0):
    return bd.loft([section_face(r, grow) for r in rows], ruled=True)


def cavity_solid(grow=0.0, floor_z=0.0):
    rows = [(max(r[0], floor_z),) + r[1:] for r in SECTIONS]
    body = loft_sections(rows, grow)
    if FLOOR_FILLET > 0:
        floor_edges = body.edges().filter_by_position(bd.Axis.Z, floor_z - 0.01, floor_z + 0.01)
        body = bd.fillet(floor_edges, radius=FLOOR_FILLET)
    return body


def opening_size(row):
    pts = section_points(row)
    xs = [p[0] for p in pts]
    return max(xs) - min(xs), pts[2][1] - pts[1][1], pts[3][1] - pts[0][1]


# ---------------------------------------------------------------- models
@model
def bin_cavity():
    """The air volume of the bin, felt floor to rim: the largest solid that touches every wall."""
    body = cavity_solid()
    length, w_front, w_rear = opening_size(THROAT)
    # Throat: 244.5 long; widths at the corners (the bands at +/-70 mm read 182.4 / 189.0).
    assert abs(length - 244.5) < 0.5 and abs(w_front - 190.4) < 0.5 and abs(w_rear - 178.9) < 0.5, \
        (length, w_front, w_rear)
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 1e-6 and abs(bb.max.Z - RIM_Z) < 1e-6, bb
    body.label = "bin_cavity"
    body.color = CAVITY_COLOR
    return body


@model
def bin_shell():
    """The bin walls and a flat deck at rim height, for interference checks with a design.

    Wall thickness and the deck are not measured; only the inner surfaces are.
    """
    rows_up = list(SECTIONS) + [(RIM_Z + 10.0,) + SECTIONS[-1][1:]]
    inner = loft_sections(rows_up)
    outer = loft_sections(SECTIONS, grow=SHELL_WALL)
    floor = bd.extrude(section_face(SECTIONS[0], grow=SHELL_WALL), amount=SHELL_WALL, dir=(0, 0, -1))
    walls = (outer + floor) - inner
    top_l, _, _ = opening_size(SECTIONS[-1])
    deck_face = bd.Pos(0, 0, RIM_Z) * bd.RectangleRounded(
        top_l + 2 * DECK_MARGIN, 200 + 2 * DECK_MARGIN, 15)
    deck = bd.extrude(deck_face, amount=SHELL_WALL, dir=(0, 0, -1)) - inner
    body = walls + deck
    body.label = "bin_shell"
    body.color = SHELL_COLOR
    return body


@model
def max_insert_envelope():
    """The cavity shrunk by `fit_clearance` on every wall and lifted off the floor by it:
    the largest drop-in insert that still slides in."""
    body = cavity_solid(grow=-FIT_CLEARANCE, floor_z=FIT_CLEARANCE)
    body.label = "max_insert_envelope"
    body.color = ENVELOPE_COLOR
    return body


@model
def bin_cavity_assembly():
    """Shell and the insert envelope together (the envelope sits in the shell)."""
    shell = bin_shell().shape
    env = max_insert_envelope().shape
    return bd.Compound(children=[shell, env], label="bin_cavity_assembly")


if __name__ == "__main__":
    bin_cavity()
    bin_shell()
    max_insert_envelope()
    bin_cavity_assembly()
