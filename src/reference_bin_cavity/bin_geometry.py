"""Measured sections of the Sorento armrest bin, and the fitting helpers the designs share.

A plain module (no models, no params): `sorento_armrest_bin_cavity.py` builds the reference
model from it, and the organizer designs import it to size their tubs to the scanned bin.
Numbers and method: `docs/measurements.md`, sections 5-6.

Frame (mm, +Z up), the same as the cavity model and the designs:
  -X  front of the car (console buttons)                 +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  Z = 0 on the felt floor; X = Y = 0 at the centre of the throat (Z = 175).
`mirror=True` gives the bin mirrored across the car's centre line (y -> -y): a design built
mirrored for LHD and then mirrored back as a whole fits the same, unmirrored bin.
"""

import build123d as bd

RIM_Z = 194.0          # side-wall tops; the front lip peaks at ~196
THROAT_Z = 175.0       # narrowest section a part hanging from the rim must pass
CORNER_RADIUS = 3.0    # plan corners of the bin (measured 2-5)

# Inner wall positions in the scan frame: x forward, y = car's right, mm. Side walls are
# measured at x = XM - 70 ("_rear") and XM + 70 ("_front") and are straight lines between.
# How each row was made: see the cavity model's docstring.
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
THROAT = next(s for s in SECTIONS if s[0] == THROAT_Z)
CX = (THROAT[1] + THROAT[2]) / 2                 # throat centre, scan frame
CY = (THROAT[3] + THROAT[4] + THROAT[5] + THROAT[6]) / 4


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


def fit_box(z_lo, z_hi, tans, clearance, mirror=False, step=1.0):
    """The largest drafted box that stays `clearance` inside every wall of the bin from bin
    height z_lo to z_hi. Returns its outline (x_front, x_rear, y_left, y_right) at z_hi.

    Front and rear come from the end walls; each side from the bin's side wall at whichever
    end of the box it is narrowest (the driver-side wall angles out toward the front).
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
