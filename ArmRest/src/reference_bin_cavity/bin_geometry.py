"""Measured sections of the Sorento armrest bin, and the fitting helpers the designs share.

A plain module (no models, no params): `sorento_armrest_bin_cavity.py` builds the reference
model from it, and the organizer designs import it to size their tubs to the scanned bin.
Numbers and method: `docs/measurements.md`, section 11 (the Creality scan, which sets every
number here since 2026-12-05) and section 5; the slotted strips under the rim, sections 10-11.

Frame (mm, +Z up), the same as the cavity model and the designs:
  -X  front of the car (console buttons)                 +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  Z = 0 on the felt floor (its mean surface: the felt waves +/-2 mm); X = Y = 0 at the centre
  of the throat (Z = 175).
`mirror=True` gives the bin mirrored across the car's centre line (y -> -y): a design built
mirrored for LHD and then mirrored back as a whole fits the same, unmirrored bin.
"""

import math

import build123d as bd

RIM_Z = 192.5         # top of the section table, just under the lowest point of the rim crest
                       # (front lip 192.7). The designs set their heights from it. The reference
                       # model carries the cavity on up to the crest itself (crest_z, below)
THROAT_Z = 175.0       # reference height: the designs' tubs end here and their collars start
CORNER_RADIUS = 6.0    # plan corners of the bin (Creality scan: front 7-8, rear 5-6)

# Inner wall positions in the scan frame: x forward, y = car's right, mm. Side walls are
# measured at x = XM - 70 ("_rear") and XM + 70 ("_front") and are straight lines between.
# Source: the Creality structured-light scan of 2026-12-05 (`OriginalScan/`, docs/measurements.md
# section 11), already centred on the throat, so XM = 0 and CX, CY come out near 0. Each end wall
# is the mean of an exact plane section over |y| < 50; each side wall a line fitted to its middle
# part (residual 0.03-0.4 mm). Above the throat the side lines are fitted to the front half only
# (the rear half carries the slotted strips, modelled apart) with the throat's plan slope held.
# Z = 0 is extrapolated from 10-25 mm (the felt hides the floor fillet).
XM = 0.0
SCANNED_SECTIONS = [
    # z,     rear,    front,  left_rear, left_front, right_rear, right_front
    (0.0,    -72.33, 106.16,  -87.33,  -90.02,  87.97,  90.78),
    (25.0,   -79.61, 108.45,  -87.08,  -89.95,  87.76,  90.71),
    (45.0,   -85.45, 110.26,  -86.98,  -90.09,  87.66,  90.81),   # side walls upright below ~50
    (65.0,   -91.25, 112.21,  -87.09,  -90.33,  87.72,  91.12),
    (85.0,   -96.97, 114.14,  -87.58,  -90.58,  88.11,  91.45),
    (105.0, -102.71, 116.19,  -88.34,  -91.35,  88.88,  92.17),
    (125.0, -108.46, 118.24,  -89.33,  -92.14,  89.75,  93.11),
    (145.0, -114.23, 120.33,  -90.49,  -93.49,  90.86,  94.42),
    (160.0, -118.65, 121.89,  -91.61,  -94.58,  91.82,  95.38),
    (175.0, -123.27, 123.42,  -92.71,  -95.82,  92.71,  96.49),
    (180.0, -125.20, 123.91,  -93.15,  -96.26,  93.11,  96.89),   # rear wall starts to round over
    (185.0, -127.66, 124.58,  -93.64,  -96.75,  93.58,  97.35),
    (188.0, -129.55, 125.14,  -94.42,  -97.53,  94.48,  98.26),   # side walls step out ~0.7 at 187
    (191.0, -131.56, 125.19,  -94.42,  -97.52,  94.50,  98.27),
    (RIM_Z, -135.11, 126.26,  -94.55,  -97.66,  94.60,  98.37),   # front lip and rear edge curl over
]
_SCANNED_THROAT = next(s for s in SCANNED_SECTIONS if s[0] == THROAT_Z)
CX = (_SCANNED_THROAT[1] + _SCANNED_THROAT[2]) / 2          # throat centre, scan frame
CY = sum(_SCANNED_THROAT[3:]) / 4


def _symmetric(row):
    """The row with its side walls centred on y = CY, keeping its width at each end.

    The bin is a symmetric trapezoid in plan with both side walls leaning alike: the 2026-11-30
    gauge fit showed it, and the Creality scan confirms it (once rolled 0.38 deg so that both
    side drafts match, both rim crests also match to 0.3 mm). The scanned rows are already
    within ~0.5 mm of symmetric; this removes the rest. Lengths and widths are unchanged.
    """
    z, rear, front, lr, lf, rr, rf = row
    half_rear, half_front = (rr - lr) / 2, (rf - lf) / 2
    return (z, rear, front, CY - half_rear, CY - half_front, CY + half_rear, CY + half_front)


SECTIONS = [_symmetric(r) for r in SCANNED_SECTIONS]
THROAT = next(s for s in SECTIONS if s[0] == THROAT_Z)


def to_model(x_fwd, y_right):
    """Scan frame -> model frame (-X front, +Y right, centred on the throat)."""
    return -(x_fwd - CX), y_right - CY


def row_at(z):
    """The section at any height from the felt to the rim, linear between measured rows."""
    if not SECTIONS[0][0] <= z <= SECTIONS[-1][0]:
        raise ValueError(f"z = {z} is outside the scanned bin (0 to {RIM_Z})")
    for a, b in zip(SECTIONS, SECTIONS[1:]):
        if z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return (z,) + tuple(p + (q - p) * t for p, q in zip(a[1:], b[1:]))


def section_points(row, grow=0.0, mirror=False):
    """Corner points of one section, model frame, its walls moved out by `grow` mm."""
    _, rear, front, lr, lf, rr, rf = row
    rear, front = rear - grow, front + grow

    def side(y_rear, y_front, x):
        return y_rear + (y_front - y_rear) * (x - (XM - 70)) / 140.0

    left = lambda x: side(lr, lf, x) - grow
    right = lambda x: side(rr, rf, x) + grow
    pts = [to_model(rear, left(rear)), to_model(front, left(front)),
           to_model(front, right(front)), to_model(rear, right(rear))]
    if mirror:
        pts = [(x, -y) for x, y in reversed(pts)]
    return pts


def section_face(row, grow=0.0, radius=CORNER_RADIUS, mirror=False):
    z = row[0]
    pts = [(x, y, z) for x, y in section_points(row, grow, mirror)]
    return bd.Face(bd.FilletPolyline(*pts, radius=radius, close=True))


def loft_sections(rows, grow=0.0, radius=CORNER_RADIUS, mirror=False):
    return bd.loft([section_face(r, grow, radius, mirror) for r in rows], ruled=True)


def cavity_loft(z0, z1, grow=0.0, extend=0.0, mirror=False):
    """The cavity between bin heights z0 and z1, walls moved out by `grow` (negative: in).

    `extend` > 0 carries the top section straight up that far, past the scanned rim: the
    space above the opening, assumed at least as large as the opening itself.
    """
    rows = [row_at(z0)] + [r for r in SECTIONS if z0 < r[0] < z1] + [row_at(z1)]
    radius = CORNER_RADIUS + max(grow, 0.0)
    body = loft_sections(rows, grow, radius, mirror)
    if extend > 0:
        top = section_face(rows[-1], grow, radius, mirror)
        body = body + bd.extrude(top, amount=extend, dir=(0, 0, 1))
    return body


# ---------------------------------------------------------------- rim crest
# The bin's top edge is the crest of the bead the walls curl over into (docs/measurements.md
# section 11), not RIM_Z. Along the front lip and both side walls it lies in one plane, rising
# toward the rear: Z = 195.32 + 0.01993 X (1.14 deg; over X -124 to 122 the two sides' mean is
# within 0.15 mm, rms 0.05; the front lip, 192.7, lies on it too). At the rear corners it climbs
# into the rear trim, reaching the top of the step behind the rear ledge (201.5 at X 139). Left
# and right agree within 0.3 mm, and it is level across the bin, so it depends on X only.
# Above RIM_Z the side and front walls curl outward, so the cavity is carried straight up from
# the RIM_Z section to the crest: all of that is air. At the rear the wall rounds over past RIM_Z
# onto a ledge rising to Z 193.9 at X 139, where a vertical step goes up to the crest. Above the
# ledge the cavity reaches back to the step.
CREST_LINE = (195.32, 0.01993)          # crest Z at X = 0, rise per mm of X (front lip, side walls)
CREST_REAR = ((124.0, 197.79), (128.0, 198.45), (132.0, 199.4), (136.0, 200.8), (139.0, 201.5))
CREST_TOP_Z = CREST_REAR[-1][1]         # the highest point, at the rear step; level beyond it
LEDGE_Z, LEDGE_X = 193.9, 139.0         # the rear ledge's back edge: the foot of the step
LEDGE_RADIUS = 14.0                     # plan corners over the ledge: the step's ends swing in to
                                        # the side walls (solid from |Y| 88 at X 136, 84 at X 138)


def crest_z(x):
    """Height of the rim crest at x (model frame), the top of the reference cavity."""
    if x <= CREST_REAR[0][0]:
        return CREST_LINE[0] + CREST_LINE[1] * x
    for (x0, z0), (x1, z1) in zip(CREST_REAR, CREST_REAR[1:]):
        if x <= x1:
            return z0 + (z1 - z0) * (x - x0) / (x1 - x0)
    return CREST_TOP_Z


def rim_rows(z_top):
    """Sections above RIM_Z, up to z_top (above CREST_TOP_Z, to be cut by under_crest): the side
    walls and front lip carried straight up from the RIM_Z section, the rear moved back over the
    ledge to its step. Loft them with LEDGE_RADIUS corners. For the reference model only: row_at
    and the designs stop at RIM_Z."""
    top = SECTIONS[-1]
    rear = CX - LEDGE_X                                # scan frame (x forward) of model X = LEDGE_X
    return [(LEDGE_Z, rear) + top[2:], (z_top, rear) + top[2:]]


def _under(zfun, breaks, z0, x0=-220.0, x1=220.0, half_width=220.0):
    """A prism across the bin from z0 up to zfun(x), piecewise linear between `breaks` in x."""
    xs = [x0] + [x for x in breaks if x0 < x < x1] + [x1]
    pts = [(x, -half_width, zfun(x)) for x in xs] + [(x1, -half_width, z0), (x0, -half_width, z0)]
    return bd.extrude(bd.Face(bd.Polyline(*pts, close=True)), amount=2 * half_width, dir=(0, 1, 0))


def under_crest(z0=-20.0, drop=0.0):
    """A prism across the bin from z0 up to the crest less `drop`: intersect a solid with it to cut
    its top to the rim crest."""
    return _under(lambda x: crest_z(x) - drop, [x for x, _ in CREST_REAR], z0)


# ---------------------------------------------------------------- wall step
# A shallow ledge runs along the front wall and both side walls, 7.85 mm under the rim crest and
# parallel to it (docs/measurements.md section 11): below it each wall leans out ~0.1 mm per mm of
# height, at it the wall steps out 0.5-0.8 mm (median 0.62; front wall 0.6-1.0), and above it the
# wall stands upright to the rim. Fitted at 64 side-wall sections (X -118 to 2, rms 0.33 mm): Z =
# 187.47 + 0.0199 X, so 185.0 at the front wall (measured 184.8-185.8 there) and 187.5 at X 0.
# Along the rear half the slotted strips' pads stand in front of it, their shelf 0.3-0.6 mm above
# it. The rear wall has no step: it rounds over. The section table straddles it (rows 185 and 188),
# which a loft of level sections would smear into a 3 mm slope; the reference model joins two lofts
# at this tilted plane instead (lower_rows, upper_rows).
STEP_LINE = (CREST_LINE[0] - 7.85, CREST_LINE[1])   # step Z at X = 0, rise per mm of X
STEP_BELOW_Z = 185.0                    # the highest table row below the step all along the walls
STEP_ROW_LO = 180.0                     # the lower walls lean on above STEP_BELOW_Z as from this row


def step_z(x):
    """Height of the wall step (the shallow ledge) at x."""
    return STEP_LINE[0] + STEP_LINE[1] * x


def under_step(lift=0.0, z0=-20.0):
    """A prism across the bin from z0 up to the wall step raised by `lift`."""
    return _under(lambda x: step_z(x) + lift, [], z0)


def lower_rows():
    """The walls under the step: the table up to STEP_BELOW_Z, then rows at the table's heights
    above it up to RIM_Z with the front and side walls carried on at their lean (as between
    STEP_ROW_LO and STEP_BELOW_Z) and the rear wall as measured. Cut at the step (under_step)."""
    lo = next(r for r in SECTIONS if r[0] == STEP_ROW_LO)
    hi = next(r for r in SECTIONS if r[0] == STEP_BELOW_Z)
    rows = [r for r in SECTIONS if r[0] <= STEP_BELOW_Z]
    for r in SECTIONS:
        if r[0] > STEP_BELOW_Z:
            t = (r[0] - STEP_BELOW_Z) / (STEP_BELOW_Z - STEP_ROW_LO)
            rows.append((r[0], r[1]) + tuple(b + (b - a) * t for a, b in zip(lo[2:], hi[2:])))
    return rows


def upper_rows():
    """The walls over the step: the table's rows above STEP_BELOW_Z, carried down upright (front
    and side walls as in the first row above it, the rear wall as measured) to STEP_ROW_LO, below
    the lowest step. Used above the step only."""
    first = next(r for r in SECTIONS if r[0] > STEP_BELOW_Z)
    rows = [(r[0], r[1]) + first[2:] for r in SECTIONS if STEP_ROW_LO <= r[0] <= STEP_BELOW_Z]
    return rows + [r for r in SECTIONS if r[0] > STEP_BELOW_Z]


def walls(z, mirror=False):
    """Inner walls at bin height z, model frame: x_front (< 0), x_rear (> 0), and the side
    walls as functions of x: left(x) (< 0) and right(x) (> 0)."""
    _, rear, front, lr, lf, rr, rf = row_at(z)
    x_front, x_rear = -(front - CX), -(rear - CX)
    xb_rear, xb_front = -(XM - 70 - CX), -(XM + 70 - CX)

    def line(y_rear, y_front):
        return lambda x: y_rear + (y_front - y_rear) * (x - xb_rear) / (xb_front - xb_rear) - CY

    left, right = line(lr, lf), line(rr, rf)
    if mirror:
        left, right = (lambda x: -line(rr, rf)(x)), (lambda x: -line(lr, lf)(x))
    return x_front, x_rear, left, right


# ---------------------------------------------------------------- slot strips
# Both side walls carry a slotted strip along their rear half, just under the rim: the mount of
# the factory sliding tray (found in scan 6, measured in the Creality scan; docs/measurements.md
# sections 10-11). Both sides alike (left and right within 0.3 mm), model frame (+X rear).
# A depth `d` is mm into the bin from the side wall's line at the throat (THROAT_Z), so it keeps
# the wall's plan taper; d < 0 lies behind that line.
#
#  - Pads: three, parted by two gaps that go down to the wall. A pad's face stands d into the bin
#    (STRIP_PADS, deeper toward the rear); its underside bevels from the wall line at
#    STRIP_BOTTOM_Z to the face at STRIP_FACE_Z; its top is a flat shelf at strip_shelf_z(x),
#    rising toward the rear like the rim crest.
#  - Fins: each pad's end beside a gap reaches lower, to STRIP_FIN_Z, STRIP_FIN_SETBACK behind
#    the face.
#  - Tabs: four per side stand up from the shelf (STRIP_TABS), 2.2-2.6 mm thick, their face
#    0.6-0.8 mm behind the pad's face. Behind each tab a slot, 1.6-1.9 mm wide, runs down to the
#    shelf between the tab's back and the upper wall (strip_wall_d). The scan under-reads so
#    narrow a groove (its floor and width are +/-0.3); the factory tray hooks into these slots.
#  - Upper wall: above the shelf the side wall stands up to 1 mm further in than the cavity's
#    wall line toward the rear (the section table fits the front half there), straight up to the
#    rim crest; slot_strips carries it as a backing, so each slot has its real width. In front of
#    X ~40 the backing lies behind the cavity's wall and cuts nothing.
# The pads' plan ends and the tabs' top corners are rounded (r ~1-3 mm); the model keeps them
# square. The "windows" seen in scan 6's photos are markings on the pad faces, not openings.
STRIP_FRONT_X = 6.0                     # pad 1's front end (it rounds in over X 5.5-9 in plan)
STRIP_REAR_X = 180.0                    # past the rear wall at every height
STRIP_PADS = (                          # x_front, x_rear, face d at each end (linear between)
    (6.0, 38.4, 2.93, 3.08),
    (44.0, 93.5, 3.10, 3.66),
    (99.0, 127.0, 3.83, 4.50),          # carried on at 4.50 into the rear wall
)
STRIP_BOTTOM_Z = 177.6                  # the bevel leaves the wall line (d = 0) here...
STRIP_FACE_Z = 187.0                    # ...and reaches the pad's face here
STRIP_SHELF = (188.06, 0.0206)          # pad tops: Z at X = 0, rise per mm of X (188.2 at X 6, 190.7 at 127)
STRIP_FINS = ((36.6, 38.4), (44.0, 46.2), (91.8, 93.5), (99.0, 101.3))   # X from-to
STRIP_FIN_Z = 176.5                     # fin bottoms
STRIP_FIN_SETBACK = 0.8                 # fin face, behind the pad's face
STRIP_TABS = (                          # x_front, x_rear, face d, back d, top Z
    (12.7, 35.2, 2.17, 0.01, 192.45),
    (47.7, 62.8, 2.46, 0.06, 193.10),
    (73.9, 88.8, 2.76, 0.57, 193.55),
    (102.8, 117.4, 3.47, 0.83, 194.15),
)
STRIP_WALL_D = (-2.135, 0.01077)        # upper wall above the shelf: d at X = 0, change per mm of X
STRIP_WALL_Z = 186.0                    # the backing's bottom (below every shelf)
STRIP_WALL_TOP_Z = CREST_TOP_Z + 1.0    # the backing's top: the upper wall stands up to the crest
                                        # (cut there by under_crest) rather than curling out
STRIP_TOP_Z = 194.5                     # top of the strip solids, over the highest tab (the wall
                                        # behind curls out to the crest, 195.4-197.8 along the strips)
STRIP_BACK = 25.0                       # how far each strip solid reaches out behind the wall line


def strip_shelf_z(x):
    """Height of the pads' top shelf (and of the slots' floor) at x."""
    return STRIP_SHELF[0] + STRIP_SHELF[1] * x


def strip_wall_d(x):
    """Depth of the upper wall above the shelf at x: the back of each tab's slot."""
    return STRIP_WALL_D[0] + STRIP_WALL_D[1] * x


def _pad_spans():
    """The pads as (x0, x1, d0, d1), the last one carried on to STRIP_REAR_X."""
    *pads, (x0, x1, d0, d1) = STRIP_PADS
    return pads + [(x0, x1, d0, d1), (x1, STRIP_REAR_X, d1, d1)]


def _lerp(x0, x1, v0, v1):
    return lambda x: v0 + (v1 - v0) * (x - x0) / (x1 - x0)


def strip_y(d, x, side, mirror=False):
    """Y of the point d into the bin at x on the side wall `side` (-1 left, +1 right; in the
    mirrored bin the sides swap their tabs' layout along with the walls)."""
    face = dict(_strip_faces(mirror))[side]
    return face(x) - side * d


def _strip_faces(mirror):
    """Each strip's wall line y(x), with the side's outward sign: its side wall at the throat."""
    _, _, left, right = walls(THROAT_Z, mirror)
    return ((-1, left), (1, right))


def _ruled(profile, x0, x1, side, face):
    """A solid along X from x0 to x1, ruled between its end sections: `profile(x)` gives (d, z)
    points, d measured into the bin from the wall line `face`, which runs at the wall's plan taper."""
    def section(x):
        return bd.Face(bd.Polyline(*[(x, face(x) - side * d, z) for d, z in profile(x)], close=True))
    return bd.loft([section(x0), section(x1)], ruled=True)


def _union(parts):
    out = parts[0]
    for p in parts[1:]:
        out += p
    return out


STRIP_FEATURES = ("pads", "fins", "tabs", "wall")


def slot_strips(grow=0.0, mirror=False, features=STRIP_FEATURES):
    """The two slotted strips as one solid: pads, fins, tabs and the upper wall behind the tabs'
    slots (`cavity_loft` leaves them out). A cavity is `cavity_loft(...) - slot_strips()`.
    `features` picks some of them only (ledge_block and strip_tab_notches use that).

    `grow` works as in `cavity_loft`: negative makes the clearance envelope, every face moved that
    far into the bin (faces in, bottoms down, ends out, tops up; the bevel moves a little further).
    The slots behind the tabs are ~1.8 mm wide, so a clearance of 0.9 or more closes them.
    The upper wall's backing stands above the rim crest (STRIP_WALL_TOP_Z): cut it with under_crest.
    """
    g = -grow                                          # > 0: the envelope's extra size
    back, z_bot, z_face = -STRIP_BACK, STRIP_BOTTOM_Z - g, STRIP_FACE_Z - g
    parts = []
    for side, face in _strip_faces(mirror):
        spans = _pad_spans()
        for i, (x0, x1, d0, d1) in enumerate(spans if "pads" in features else ()):
            pd = _lerp(x0, x1, d0, d1)
            pad = lambda x, pd=pd: [(back, z_bot), (g, z_bot), (pd(x) + g, z_face),
                                    (pd(x) + g, strip_shelf_z(x) + g), (back, strip_shelf_z(x) + g)]
            a = x0 - g if i == 0 or spans[i - 1][1] != x0 else x0   # grow only the gap ends
            b = x1 + g if i == len(spans) - 1 or spans[i + 1][0] != x1 else x1
            parts.append(_ruled(pad, a, b, side, face))
        for a, b in STRIP_FINS if "fins" in features else ():
            x0, x1, d0, d1 = next(s for s in spans if s[0] - 1 <= a and b <= s[1] + 1)
            pd = _lerp(x0, x1, d0, d1)
            fin = lambda x, pd=pd: [(back, STRIP_FIN_Z - g), (pd(x) - STRIP_FIN_SETBACK + g, STRIP_FIN_Z - g),
                                    (pd(x) - STRIP_FIN_SETBACK + g, z_face + 1), (back, z_face + 1)]
            parts.append(_ruled(fin, a - g, b + g, side, face))
        for a, b, d_face, d_back, top in STRIP_TABS if "tabs" in features else ():
            tab = lambda x, df=d_face, db=d_back, t=top: [
                (db - g, strip_shelf_z(x) - 1), (df + g, strip_shelf_z(x) - 1), (df + g, t + g), (db - g, t + g)]
            parts.append(_ruled(tab, a - g, b + g, side, face))
        wall_top = STRIP_WALL_TOP_Z + g
        wall = lambda x: [(back, STRIP_WALL_Z - g), (strip_wall_d(x) + g, STRIP_WALL_Z - g),
                          (strip_wall_d(x) + g, wall_top), (back, wall_top)]
        if "wall" in features:
            parts.append(_ruled(wall, STRIP_FRONT_X - g, STRIP_REAR_X, side, face))
    return _union(parts)


def strip_envelope(clearance=0.0, z0=THROAT_Z, z1=STRIP_TOP_Z, mirror=False):
    """Upright prisms over both strips' plan footprints (faces moved `clearance` into the bin,
    front end `clearance` forward), from z0 to z1: what a part must keep out of to pass the strips
    going down. Unlike `slot_strips` it has no bevel, fins, gaps, tabs or slots: across each gap
    its face runs straight from one pad to the next."""
    spans = _pad_spans()
    pts = [(STRIP_FRONT_X - clearance, spans[0][2])]
    for x0, x1, d0, d1 in spans:
        pts += [(x0, d0), (x1, d1)]
    pts = [p for i, p in enumerate(pts) if i == 0 or p[0] > pts[i - 1][0]]   # drop the pad-1 repeat
    parts = []
    for side, face in _strip_faces(mirror):
        for (xa, da), (xb, db) in zip(pts, pts[1:]):
            if xb - xa < 1e-6:
                continue
            pd = _lerp(xa, xb, da, db)
            prof = lambda x, pd=pd: [(-STRIP_BACK, z0), (pd(x) + clearance, z0),
                                     (pd(x) + clearance, z1), (-STRIP_BACK, z1)]
            parts.append(_ruled(prof, xa, xb, side, face))
    return _union(parts)


# ---------------------------------------------------------------- fitting a part to the bin
# How the designs sit (docs/measurements.md section 9): each is a drafted tub whose side walls,
# along the rear half, keep out of the strips (strip_relief), past which it has to go on its way
# down, and whose rim (ledge_block) rests on the ledges under the bin's top: the wall step along
# the front wall and the front half of the side walls, the strips' shelf along the rear half,
# with the strips' tabs in notches in it (strip_tab_notches), like the factory tray.
STRIP_LINE = ((STRIP_FRONT_X, STRIP_PADS[0][2]), (STRIP_PADS[-1][1], STRIP_PADS[-1][3]))
STRIP_RELIEF_TAPER = 2.0                # the relief's front end: mm along X per mm into the bin
STRIP_RELIEF_RADIUS = 12.0              # its corners, in plan (shaves <= 0.33 mm off the taper corner)
RIM_BAND_ROWS = (188.0, 191.0)          # rows a part's band above the throat may be cut to (band_clip_z)


def band_clip_z(z_top):
    """The row from which a part's band above the throat is cut to the cavity carried straight
    up: the highest of RIM_BAND_ROWS at least 3 mm under the part's top (bin heights). Above 191
    the front lip and the rear edge curl over (35 and 23 deg from level): a band cut to them
    would overhang too far to print and end in a knife edge at its top."""
    rows = [z for z in RIM_BAND_ROWS if z <= z_top - 3.0]
    assert rows, f"a part's top at {z_top} is too low for a band above the throat"
    return max(rows)


def strip_line_d(x):
    """Depth of one straight line in front of every pad: from pad 1's front (2.93 at X 6) to pad
    3's rear (4.50 at X 127), level behind it. Up to 0.4 mm in front of the pads (at X 93.5)."""
    (x0, d0), (x1, d1) = STRIP_LINE
    return d0 + (d1 - d0) * (min(max(x, x0), x1) - x0) / (x1 - x0)


def strip_relief(clearance, z0, z1, tan=0.0, z_ref=None, wall=0.0, mirror=False):
    """What a part's side walls keep out of to pass the strips, on both sides, bin frame.

    On each side, everything behind one plane face, from bin height z0 to z1. At z_ref (default
    z1) the face lies `clearance` in front of strip_line_d; going down it leans into the bin by
    `tan` per mm, like a drafted side wall. A part that stays out of it, and whose top is at z_ref
    or below, keeps `clearance` from strip_envelope on its way down. At the front the face turns
    out toward the wall at STRIP_RELIEF_TAPER (from X = STRIP_FRONT_X - clearance), rather than
    stepping out, so a wall that follows it has no step to round.

    `wall` > 0 gives the inside of such a wall, `wall` thick: the face `wall` further into the
    bin, and the taper moved so that it stays `wall` from the outer one.
    """
    x0 = STRIP_FRONT_X - clearance - wall * (math.hypot(1.0, STRIP_RELIEF_TAPER) - STRIP_RELIEF_TAPER)
    z_ref = z1 if z_ref is None else z_ref

    def plan(z):
        dz = (z_ref - z) * tan
        depth = lambda x: strip_line_d(x) + clearance + wall + dz
        d0 = depth(x0)
        pts = [(x0 - STRIP_RELIEF_TAPER * (d0 + STRIP_BACK), -STRIP_BACK), (x0, d0),
               (STRIP_LINE[1][0], depth(STRIP_LINE[1][0])), (STRIP_REAR_X, depth(STRIP_REAR_X)),
               (STRIP_REAR_X, -STRIP_BACK)]
        return pts

    # its corners rounded in plan, STRIP_RELIEF_RADIUS where the taper meets the face (a wall
    # following it is re-entrant there, so its inside is rounded `wall` more): a sharp upright
    # corner there makes a rim fillet over it self-intersect
    radius = STRIP_RELIEF_RADIUS + wall
    parts = []
    for side, _ in _strip_faces(mirror):
        faces = [bd.Face(bd.FilletPolyline(*[(x, strip_y(d, x, side, mirror), z) for x, d in plan(z)],
                                           radius=radius, close=True)) for z in (z0, z1)]
        parts.append(bd.loft(faces, ruled=True))
    return _union(parts)


def ledge_block(gap, clearance, z_top, rear=None, mirror=False):
    """A part's rim as it rests on the ledges, bin frame: the whole opening from the ledges up to
    z_top. Cut the part's inside from it, and the tabs' notches (strip_tab_notches).

    Its underside lies on the wall step (step_z), along the front wall and the side walls; along
    the strips, on their shelf (strip_shelf_z), and below the shelf it keeps out of
    strip_relief(clearance), gaps between the pads included. Its sides are the walls above the
    step (upper_rows up to band_clip_z(z_top), then carried straight up, as a band is: the rear
    edge curls over above it) `gap` in, and around the strips the upper wall behind the tabs'
    slots `gap` off. There is no ledge along the rear wall: there it keeps `rear` (default
    `clearance`), so that it ends flush with the part's band under it.
    """
    rear = clearance if rear is None else rear
    z_clip = band_clip_z(z_top)
    rows = [(r[0], r[1] + rear - gap) + r[2:] for r in upper_rows() if r[0] <= z_clip]
    z0 = rows[0][0]
    body = loft_sections(rows, -gap, mirror=mirror)
    top = section_face(rows[-1], -gap, mirror=mirror)
    body = body + bd.extrude(top, amount=z_top - z_clip + 1.0, dir=(0, 0, 1))
    body = body & (bd.Pos(0, 0, (z0 + z_top) / 2) * bd.Box(600, 600, z_top - z0))
    body = body - under_step(z0=z0 - 1)
    below_shelf = (strip_relief(clearance, z0 - 1, z_top + 1, mirror=mirror)
                   & _under(strip_shelf_z, [], z0 - 1))
    strips = bd.Pos(0, 0, -gap) * slot_strips(-gap, mirror, features=("pads", "fins", "wall"))
    return body - below_shelf - strips


def strip_tab_notches(gap, z_top, mirror=False):
    """The strips' tabs, `gap` bigger all round and carried up past z_top, bin frame: cut from a
    part's rim (ledge_block) they leave a notch for each tab, open below and above, and, between
    the notch and the wall, a hook that stands in the tab's slot down to the shelf (the slot's
    width less 2 x gap thick: 1.0-1.3 mm at a gap of 0.3)."""
    parts = []
    for side, face in _strip_faces(mirror):
        for a, b, d_face, d_back, _ in STRIP_TABS:
            tab = lambda x, df=d_face, db=d_back: [
                (db - gap, strip_shelf_z(x) - 1), (df + gap, strip_shelf_z(x) - 1),
                (df + gap, z_top + 1), (db - gap, z_top + 1)]
            parts.append(_ruled(tab, a - gap, b + gap, side, face))
    return _union(parts)


# ---------------------------------------------------------------- drafted boxes
class DraftedBox:
    """A rounded-rectangle tub whose four walls each lean out at their own draft.

    Given by its outline at height z_ref: x_front < x_rear, y_left < y_right, and the
    tangents of the front, rear, left and right drafts (outward going up).
    """

    def __init__(self, x_front, x_rear, y_left, y_right, z_ref, tans, radius):
        self.top = (x_front, x_rear, y_left, y_right)
        self.z_ref = z_ref
        self.tans = tans
        self.radius = radius

    def bounds(self, z, inset=0.0):
        """(x_front, x_rear, y_left, y_right) at height z, every wall moved in by `inset`."""
        xf, xr, yl, yr = self.top
        tf, tr, tl, tri = self.tans
        d = self.z_ref - z
        return (xf + d * tf + inset, xr - d * tr - inset, yl + d * tl + inset, yr - d * tri - inset)

    def section(self, z, inset=0.0, at=None):
        """The outline at height z, moved in by `inset`; placed at height `at` (default z)."""
        xf, xr, yl, yr = self.bounds(z, inset)
        r = max(self.radius - inset, 0.5)
        z_at = z if at is None else at
        return bd.Pos((xf + xr) / 2, (yl + yr) / 2, z_at) * bd.RectangleRounded(xr - xf, yr - yl, r).face()

    def loft(self, z0, z1, inset=0.0):
        return bd.loft([self.section(z0, inset), self.section(z1, inset)], ruled=True)

    def flare(self, z0, z1, inset=0.0):
        """From the section at z0, flaring out at 45 deg up to z1 (a chamfer under a collar)."""
        return bd.loft([self.section(z0, inset), self.section(z0, inset - (z1 - z0), at=z1)], ruled=True)

    def moved(self, dx=0.0, dy=0.0, dz=0.0):
        xf, xr, yl, yr = self.top
        return DraftedBox(xf + dx, xr + dx, yl + dy, yr + dy, self.z_ref + dz, self.tans, self.radius)


class FittedTub:
    """A tub that follows the scanned cavity `clearance` inside it from bin height z_lo to z_hi,
    instead of a rectangle with a draft per wall (DraftedBox): its plan tapers like the bin's
    (the side walls splay out toward the front, ~4.5 mm a side over the bin's length) and each
    wall leans as the bin's does at each height (the side walls upright below ~50 mm, then ~3 deg).

    Each section is the table's row at that height, `clearance` in, and no larger than any row
    above it up to RIM_Z (the side walls narrow 0.35 mm from the felt to 45 mm), so the tub goes
    in from above. The slotted strips are left out: keep clear of them separately.

    Heights are the part's (z = 0 at its underside, bin height z_lo); the plan is the bin's frame.
    Beyond 0 and z_hi it carries on at its end rows' lean.
    """

    def __init__(self, z_lo, z_hi, clearance, radius, mirror=False):
        rows = [row_at(z_lo)] + [r for r in SECTIONS if z_lo < r[0] < z_hi] + [row_at(z_hi)]
        self.rows = []
        for r in rows:
            above = [r] + [s for s in SECTIONS if s[0] > r[0]]
            inner = (max, min, max, max, min, min)        # rear, front, left x2, right x2: the innermost
            self.rows.append((r[0] - z_lo,) + tuple(f(s[i + 1] for s in above) for i, f in enumerate(inner)))
        self.clearance, self.radius, self.mirror = clearance, radius, mirror
        self.height = z_hi - z_lo

    def row(self, z):
        """The (clamped) table row at part height z, linear between rows, extrapolated past the ends."""
        rows = self.rows
        i = 0 if z <= rows[0][0] else len(rows) - 2 if z >= rows[-1][0] else \
            next(k for k in range(len(rows) - 1) if z <= rows[k + 1][0])
        a, b = rows[i], rows[i + 1]
        t = (z - a[0]) / (b[0] - a[0])
        return (z,) + tuple(p + (q - p) * t for p, q in zip(a[1:], b[1:]))

    def points(self, z, inset=0.0):
        """Plan corners at part height z, every wall moved in by `inset` more."""
        return section_points(self.row(z), -(self.clearance + inset), self.mirror)

    def walls(self, z, inset=0.0):
        """(x_front, x_rear, left(x), right(x)) at part height z, walls moved in by `inset`."""
        # unmirrored corners: rear-left, front-left, front-right, rear-right
        (xr, yl0), (xf, yl1), (_, yr1), (_, yr0) = section_points(self.row(z), -(self.clearance + inset))

        def line(y0, y1, s=1.0):
            return lambda x: s * (y0 + (y1 - y0) * (x - xr) / (xf - xr))
        if self.mirror:
            return xf, xr, line(yr0, yr1, -1.0), line(yl0, yl1, -1.0)
        return xf, xr, line(yl0, yl1), line(yr0, yr1)

    def section(self, z, inset=0.0, at=None):
        """The outline at part height z, moved in by `inset`; placed at height `at` (default z)."""
        z_at = z if at is None else at
        # counter-clockwise (section_points runs clockwise): a loft of clockwise faces is a valid
        # solid, but cutting it from another left inside-out pieces
        pts = [(x, y, z_at) for x, y in reversed(self.points(z, inset))]
        return bd.Face(bd.FilletPolyline(*pts, radius=max(self.radius - inset, 0.5), close=True))

    def sections(self, z0, z1, inset=0.0):
        """The outlines at z0, at each row strictly between, and at z1: loft them ruled."""
        zs = [z0] + [r[0] for r in self.rows if z0 + 1e-6 < r[0] < z1 - 1e-6] + [z1]
        return [self.section(z, inset) for z in zs]

    def loft(self, z0, z1, inset=0.0):
        return bd.loft(self.sections(z0, z1, inset), ruled=True)

    def max_lean(self, z0, z1):
        """The steepest any wall leans out (mm per mm of height) between part heights z0 and z1."""
        zs = [z0] + [r[0] for r in self.rows if z0 < r[0] < z1] + [z1]
        lean = 0.0
        for a, b in zip(zs, zs[1:]):
            fa, ra, la, ria = self.walls(a)
            fb, rb, lb, rib = self.walls(b)
            lean = max(lean, (fa - fb) / (b - a), (rb - ra) / (b - a))
            for x in (fa, ra):
                lean = max(lean, (la(x) - lb(x)) / (b - a), (rib(x) - ria(x)) / (b - a))
        return lean


def fit_box(z_lo, z_hi, tans, clearance, mirror=False, step=1.0):
    """The largest drafted box that stays `clearance` inside every wall of the bin from bin
    height z_lo to z_hi. Returns its outline (x_front, x_rear, y_left, y_right) at z_hi.

    Front and rear come from the end walls; each side from the bin's side wall at whichever
    end of the box it is narrowest (both side walls angle out toward the front).
    """
    tf, tr, tl, tri = tans
    zs = sorted({z_lo, z_hi, *[r[0] for r in SECTIONS if z_lo < r[0] < z_hi],
                 *[z_lo + k * step for k in range(int((z_hi - z_lo) / step) + 1)]})
    xf = max(walls(z, mirror)[0] + clearance - (z_hi - z) * tf for z in zs)
    xr = min(walls(z, mirror)[1] - clearance + (z_hi - z) * tr for z in zs)
    yl, yr = -1e9, 1e9
    for z in zs:
        _, _, left, right = walls(z, mirror)
        ends = (xf + (z_hi - z) * tf, xr - (z_hi - z) * tr)
        yl = max(yl, max(left(x) for x in ends) + clearance - (z_hi - z) * tl)
        yr = min(yr, min(right(x) for x in ends) - clearance + (z_hi - z) * tri)
    return xf, xr, yl, yr


# ---------------------------------------------------------------- rounding a rim
def fillet_top(shape, z, radius, fallback=(0.5, 0.25)):
    """Round every edge of the faces lying at height z.

    If the full radius fails on them all together, round edge by edge: each edge gets the
    largest radius (radius, then radius times each `fallback`) that still builds with the ones
    already taken, and an edge that takes none stays sharp (each pass prints what it did).
    A generic helper, here because all the designs round their rims with it.
    """
    faces = [f for f in shape.faces().filter_by(bd.Axis.Z) if abs(f.center().Z - z) < 1e-4]
    edges = list(dict.fromkeys(e for f in faces for e in f.edges()))
    try:
        return shape.fillet(radius, edges)
    except ValueError:
        pass
    left = edges
    for r in [radius] + [radius * k for k in fallback]:
        taken, rest = [], []
        for e in left:
            try:
                shape.fillet(r, taken + [e])
                taken.append(e)
            except ValueError:
                rest.append(e)
        if taken:
            shape = shape.fillet(r, taken)
            # the fillet rebuilt the solid: find the remaining edges on it (a neighbour of a new
            # round is trimmed at its end, so match on each edge containing the other's middle)
            at_z = [n for n in shape.edges()
                    if all(abs(v.Z - z) < 1e-4 for v in n.vertices())]
            rest = [n for n in at_z if any(n.distance_to(e.center()) < 1e-4 and
                                           e.distance_to(n.center()) < 1e-4 for e in rest)]
        print(f"fillet_top z {z:.2f}: r {r:.2f} on {len(taken)} edges, {len(rest)} left")
        left = rest
        if not left:
            break
    if left:
        print(f"fillet_top z {z:.2f}: {len(left)} edges left sharp: "
              + ", ".join(f"({e.center().X:.0f},{e.center().Y:.0f})" for e in left))
    return shape
