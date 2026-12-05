"""Concept 1 (after `docs/references/Sorento_Arm_Rest_*.jpg`): centre-armrest organizer
tray for the Kia Sorento 2026, India spec (MQ4 facelift, RHD).

Sized to the scanned bin (`src/reference_bin_cavity/`, `docs/measurements.md` sections 9
and 11). The tray is a tub whose walls lean like the bin's (front 5 deg, rear 17 deg, sides
2 deg), fitted `fit_clearance` inside the scanned cavity from its floor up to the throat.
Above the throat a band flares out at 45 deg to the cavity (less the clearance), carried
straight up from where the walls start to curl over. Along the rear half both side walls step
in, leaning like the tub, to pass the slotted strips going down. The rim rests on the ledges
under the bin's top, like the factory tray: on the wall step along the front wall and the
front half of the side walls, and on the strips' shelf along the rear half, out to the walls
above them less `ledge_gap`. Each strip's four tabs stand in notches in the rim, and the rim
behind each notch hangs in the tab's slot as a hook, which locates the tray. Its top is
`top_above_rim` (+1.5) above the top of the section table: the shelf rises to 190.9 at the
rear, and the rim over it must stay 3 mm thick. That is 1.3 mm over the front lip's crest and
under the side walls' (193.1-197.8); the clearance under the closed lid is not measured.

Frame (mm, +Z up, tray floor on Z = 0, printed as modelled):
  -X  front of the car (dashboard end, latch notch)     +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  X = Y = 0 on the bin's throat centre, as in the cavity model; the tray's underside is
  Z_BASE above the bin's felt floor.

Print `fit_test_ring` (the top of the tray down past the strips) first: it should drop onto
the ledges with the tabs in its notches, level, its top `top_above_rim` above the section
table's top (192.5), i.e. at 194.0.
Process: FDM. Tray in PETG/ASA/ABS, mats in TPU 95A.
Check: cad model dfm "$ID" --process printing --technology fdm --build-volume 256x256x256
"""

import math
import sys
from pathlib import Path

import build123d as bd
from cad import model

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reference_bin_cavity"))
import bin_geometry as bg  # noqa: E402

# ---------------------------------------------------------------- parameters
TOTAL_HEIGHT = model.param("total_height", 71.0, min=30, max=150, unit="mm")
TOP_ABOVE_RIM = model.param("top_above_rim", 1.5, min=-5, max=5, unit="mm")
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0.5, max=4, unit="mm")
LEDGE_GAP = model.param("ledge_gap", 0.3, min=0.1, max=0.8, unit="mm")  # rim off the walls and tabs above the ledges
BED_SIZE = model.param("bed_size", 256.0, min=200, max=400, unit="mm")   # the part is capped 1 mm under it
FRONT_DRAFT = model.param("front_draft", 5.0, min=0, max=10, unit="deg")
REAR_DRAFT = model.param("rear_draft", 17.0, min=0, max=25, unit="deg")
SIDE_DRAFT = model.param("side_draft", 2.0, min=0, max=6, unit="deg")
WALL_THICKNESS = model.param("wall_thickness", 2.4, min=1.2, max=4, unit="mm")
FLOOR_THICKNESS = model.param("floor_thickness", 2.6, min=1.2, max=5, unit="mm")
OUTER_CORNER_RADIUS = model.param("outer_corner_radius", 8.0, min=4, max=20, unit="mm")
MIRROR_FOR_RHD = model.param("mirror_for_rhd", 1, min=0, max=1)          # 1 = RHD, 0 = LHD
INCLUDE_COIN_HOLDER = model.param("include_coin_holder", 1, min=0, max=1)
# Reliefs low on both long walls, after the aftermarket tray (probably to clear the factory
# tray's side ledges). The scans found no ledge or obstruction on either side wall, so off.
SIDE_RELIEFS = model.param("side_reliefs", 0, min=0, max=1)
MAT_CLEARANCE = model.param("mat_clearance", 0.5, min=0.2, max=1.5, unit="mm")
MAT_THICKNESS = model.param("mat_thickness", 1.6, min=1.0, max=3.0, unit="mm")

# Layout
FRONT_BAY_LENGTH = model.param("front_bay_length", 50.0, min=30, max=100, unit="mm")
SIDE_CHANNEL_WIDTH = model.param("side_channel_width", 42.0, min=36, max=70, unit="mm")
TROUGH_LENGTH = model.param("trough_length", 70.0, min=40, max=140, unit="mm")
DIVIDER_THICKNESS = model.param("divider_thickness", 2.4, min=1.2, max=4, unit="mm")
DIVIDER_DROP = model.param("divider_drop", 3.0, min=0, max=10, unit="mm")
INTERNAL_FILLET = model.param("internal_fillet", 3.0, min=1, max=5, unit="mm")

# Features (fixed by the request; edit here if needed)
RING_FROM_Z = bg.THROAT_Z - 3.0     # fit_test_ring: from here (bin height, under the strips) up
RIM_FILLET = 1.2
DIVIDER_TOP_FILLET = 1.0
NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_RADIUS = 36.0, 12.0, 4.0
RELIEF_WIDTH, RELIEF_DEPTH, RELIEF_HEIGHT, RELIEF_X = 35.0, 4.0, 18.0, 0.0
RELIEF_FILLET = 2.0
KEYHOLE_SLOT = (22.0, 9.0)          # stadium length, width
KEYHOLE_HOLE = 13.0                 # circle diameter at the slot's centre
KEYHOLE_INSET = (24.0, 24.0)        # from the main bay's rear wall, outer wall
COIN_SLOTS = (23.0, 25.5, 28.0)     # Rs 5, Rs 10, Rs 20 coin diameters
COIN_CLEARANCE = 0.8
COIN_RING_HEIGHT = 16.0
COIN_OPENING = 0.6                  # mouth chord as a fraction of the slot diameter
SCOOP_RADIUS = 10.0
TREAD_HEIGHT, TREAD_RIB, TREAD_PITCH, TREAD_ANGLE, TREAD_MARGIN = 0.5, 1.4, 6.0, 25.0, 1.5
TREAD_COLUMN = 40.0                 # width of one chevron of the zigzag tread

TRAY_COLOR = "#2B2D30"
MAT_COLOR = "#1A1A1A"

# ---------------------------------------------------------------- derived numbers
Z_BASE = bg.RIM_Z + TOP_ABOVE_RIM - TOTAL_HEIGHT    # bin height of the tray's underside
Z_CHAMFER = bg.THROAT_Z - Z_BASE                    # tub top at the throat; the band above
assert Z_BASE >= 1.0, "total_height reaches the bin floor"
assert 0 < Z_CHAMFER < TOTAL_HEIGHT - 2, "the tray's top must be above the throat"
TANS = tuple(math.tan(math.radians(a)) for a in (FRONT_DRAFT, REAR_DRAFT, SIDE_DRAFT, SIDE_DRAFT))
# the tub: the largest drafted box fit_clearance inside the bin from the tray floor to the throat
TUB = bg.DraftedBox(*bg.fit_box(Z_BASE, bg.THROAT_Z, TANS, FIT_CLEARANCE),
                    z_ref=Z_CHAMFER, tans=TANS, radius=OUTER_CORNER_RADIUS)
Z_DIV = TOTAL_HEIGHT - DIVIDER_DROP                 # divider tops
SIDE = 1.0 if MIRROR_FOR_RHD else -1.0              # side channel on the driver's side
BIG = 400.0
FIT_RING_Z0 = RING_FROM_Z - Z_BASE
assert FIT_RING_Z0 > FLOOR_THICKNESS, "the fit ring reaches the tray's floor"


def inner_box(z):
    """(x_front, x_rear, y_left, y_right) of the tray's cavity at height z, before the strip
    relief (side_wall_in has it)."""
    return TUB.bounds(z, WALL_THICKNESS)


def relief(wall=0.0):
    """The strip relief in the tray's frame: its outside (wall = 0), or the inside of a wall
    `wall` thick that follows it. It leans like the side walls."""
    return bd.Pos(0, 0, -Z_BASE) * bg.strip_relief(
        FIT_CLEARANCE, Z_BASE - 2, Z_BASE + TOTAL_HEIGHT + 4, tan=TANS[2],
        z_ref=Z_BASE + TOTAL_HEIGHT, wall=wall)


def side_wall_in(x, z, side):
    """|y| of the inner side wall on `side` at x, height z, the strip relief included (behind
    the relief's front taper)."""
    _, _, yl, yr = inner_box(z)
    y = yr if side > 0 else -yl
    if x >= bg.STRIP_FRONT_X - FIT_CLEARANCE:
        d = bg.strip_line_d(x) + FIT_CLEARANCE + WALL_THICKNESS + (TOTAL_HEIGHT - z) * TANS[2]
        y = min(y, side * bg.strip_y(d, x, side))
    return y


def cavity(z0, z1):
    return TUB.loft(z0, z1, WALL_THICKNESS) - relief(WALL_THICKNESS)


def mid_wall(z0, z1):
    """The tray's outline through the middle of its wall: clips what is fused to the wall."""
    return TUB.loft(z0, z1, WALL_THICKNESS / 2) - relief(WALL_THICKNESS / 2)


def bin_clip():
    """The scanned bin less the clearance, in the tray's frame, carried straight up from a row
    under the curl (bg.band_clip_z): the band above the throat is cut to it."""
    return bd.Pos(0, 0, -Z_BASE) * bg.cavity_loft(bg.THROAT_Z - 1, bg.band_clip_z(Z_BASE + TOTAL_HEIGHT),
                                                  grow=-(FIT_CLEARANCE - 0.02), extend=40)


# Layout at floor level (the dividers stand vertical; the walls lean out above them)
X_FRONT_IN, X_REAR_IN, Y_LEFT_IN, Y_RIGHT_IN = inner_box(FLOOR_THICKNESS)
Y_CH_WALL = Y_RIGHT_IN if SIDE > 0 else Y_LEFT_IN                 # the side channel's wall
Y_MAIN_WALL = Y_LEFT_IN if SIDE > 0 else Y_RIGHT_IN               # the main bay's outer wall
T2 = DIVIDER_THICKNESS / 2
X_DIV1 = X_FRONT_IN + FRONT_BAY_LENGTH + T2                       # front transverse divider
Y_DIV2 = Y_CH_WALL - SIDE * (SIDE_CHANNEL_WIDTH + T2)             # side channel divider
X_DIV3 = X_DIV1 + T2 + TROUGH_LENGTH + T2                         # trough | coins divider


def toward_wall(y_from, sign):
    """A y range from y_from out past the wall on the `sign` side."""
    return tuple(sorted((y_from, sign * BIG)))


# Each bay as an x range and a y range (open ends run into the wall)
CHANNEL_Y = toward_wall(Y_DIV2 + SIDE * T2, SIDE)
BAYS = {
    "front_bay": ((-BIG, X_DIV1 - T2), (-BIG, BIG)),
    "main_bay": ((X_DIV1 + T2, BIG), toward_wall(Y_DIV2 - SIDE * T2, -SIDE)),
    "trough": ((X_DIV1 + T2, X_DIV3 - T2), CHANNEL_Y),
    "coin_bay": ((X_DIV3 + T2, BIG), CHANNEL_Y),
}
COIN_SPAN = sum(d + COIN_CLEARANCE for d in COIN_SLOTS) + (len(COIN_SLOTS) + 1) * WALL_THICKNESS
assert not INCLUDE_COIN_HOLDER or X_REAR_IN - (X_DIV3 + T2) >= COIN_SPAN, (
    f"coin bay {X_REAR_IN - X_DIV3 - T2:.1f} mm long, the coin rings need {COIN_SPAN:.1f}: "
    "shorten front_bay_length or trough_length")
# the coin rings stand in a row against the channel's wall where the strip relief moves it
# in furthest: the coin bay's rear end, at the rings' foot
Y_COIN_WALL = SIDE * min(side_wall_in(x, FLOOR_THICKNESS - 0.3, SIDE) for x in (X_DIV3, X_REAR_IN))

# Side-wall reliefs (one per long wall) and the bosses that carry them inside. Each is drawn
# on +Y for its own wall and mirrored to -Y for the left wall.
_, _, Y_LEFT_OUT0, Y_RIGHT_OUT0 = TUB.bounds(0.0)
RELIEF_SIDES = ((1, Y_RIGHT_OUT0), (-1, -Y_LEFT_OUT0)) if SIDE_RELIEFS else ()  # (side, |y| of wall)
Z_RELIEF_KNEE = RELIEF_HEIGHT - RELIEF_DEPTH        # relief ceiling rises at 45 deg from here
Z_BOSS_KNEE = Z_RELIEF_KNEE - WALL_THICKNESS + WALL_THICKNESS * math.sqrt(2)


def y_boss(y_out):
    """Boss face inside the tray, for a wall y_out from Y = 0 at the tray bottom."""
    return y_out - RELIEF_DEPTH - WALL_THICKNESS


# Keyhole centre: rear-outer corner of the main bay (outer = away from the channel)
KEYHOLE_XY = (X_REAR_IN - KEYHOLE_INSET[0], Y_MAIN_WALL + SIDE * KEYHOLE_INSET[1])


# ---------------------------------------------------------------- helpers
def box_between(x, y, z):
    return bd.Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * bd.Box(
        x[1] - x[0], y[1] - y[0], z[1] - z[0])


def yz_prism(points, x0, x1):
    """A prism of a polygon drawn in (y, z), running from x0 to x1."""
    wire = bd.Wire.make_polygon([bd.Vector(x0, y, z) for y, z in points], close=True)
    return bd.extrude(bd.Face(wire), amount=x1 - x0, dir=(1, 0, 0))


def on_side(shape, side):
    return shape if side > 0 else bd.mirror(shape, bd.Plane.XZ)


def boss_solids():
    """Material inside the tray behind each side-wall relief."""
    out = []
    for side, y_out in RELIEF_SIDES:
        far, yb = y_out + 20, y_boss(y_out)
        pts = [(yb, -1.0), (far, -1.0), (far, Z_BOSS_KNEE + far - yb), (yb, Z_BOSS_KNEE)]
        half = RELIEF_WIDTH / 2 + WALL_THICKNESS
        out.append(on_side(yz_prism(pts, RELIEF_X - half, RELIEF_X + half), side))
    return out


def relief_tools():
    out = []
    for side, y_out in RELIEF_SIDES:
        far, yr = y_out + 20, y_out - RELIEF_DEPTH
        pts = [(yr, -1.0), (far, -1.0), (far, Z_RELIEF_KNEE + far - yr), (yr, Z_RELIEF_KNEE)]
        tool = yz_prism(pts, RELIEF_X - RELIEF_WIDTH / 2, RELIEF_X + RELIEF_WIDTH / 2)
        round_these = [e for e in tool.edges()
                       if e.center().Z > -0.5 and e.center().Y < far - 0.5]
        out.append(on_side(tool.fillet(RELIEF_FILLET, round_these), side))
    return out


def edge_faces(shape):
    """Map each edge (by native handle) to the faces that share it."""
    table = {}
    for f in shape.faces():
        for e in f.edges():
            table.setdefault(e, []).append(f)
    return table


def is_tangent(edge, faces):
    if len(faces) != 2:
        return False
    p = edge.center()
    n0, n1 = faces[0].normal_at(p), faces[1].normal_at(p)
    return abs(n0.dot(n1)) > 0.999


def is_concave(solid, edge, faces):
    """A re-entrant edge of `solid`: stepping off it along n0 - n1 lands inside the solid."""
    p = edge.center()
    n0, n1 = faces[0].normal_at(p), faces[1].normal_at(p)
    return solid.is_inside(p + (n0 - n1) * 0.05)


def pocket(name):
    """The air of one bay from the floor to the divider tops, its floor and corners rounded."""
    xr, yr = BAYS[name]
    air = cavity(FLOOR_THICKNESS, Z_DIV) & box_between(xr, yr, (FLOOR_THICKNESS - 1, Z_DIV + 1))
    if SIDE_RELIEFS:
        air = air - boss_solids()
    air = air.solids()[0]
    table = edge_faces(air)
    # round the bay's inside corners (convex edges of the air); the bosses' outside
    # corners (concave edges of the air) stay sharp: their 4 mm sides cannot take both
    rounds = [e for e, fs in table.items()
              if e.bounding_box().min.Z < Z_DIV - 1e-3 and not is_tangent(e, fs)
              and not is_concave(air, e, fs)]
    return air.fillet(INTERNAL_FILLET, rounds)


def stadium(length, width):
    return bd.SlotOverall(length, width).face()


def keyhole_face(grow=0.0):
    slot = stadium(KEYHOLE_SLOT[0] + 2 * grow, KEYHOLE_SLOT[1] + 2 * grow)
    hole = bd.Circle(KEYHOLE_HOLE / 2 + grow).face()
    return bd.Pos(*KEYHOLE_XY) * (slot + hole).faces()[0]


def coin_rings():
    """C-shaped coin tubes in a row along the channel's outer wall, mouths facing inward.

    A backing block fills behind the rings up to the drafted walls, so no wedge-shaped
    slot opens between a round ring and a leaning wall.
    """
    x0, x1 = BAYS["coin_bay"][0][0], X_REAR_IN
    radii = [(d + COIN_CLEARANCE) / 2 for d in COIN_SLOTS]
    w = WALL_THICKNESS
    span = 2 * sum(radii) + (len(radii) + 1) * w
    z0, z1 = FLOOR_THICKNESS - 0.3, FLOOR_THICKNESS + COIN_RING_HEIGHT
    up = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
    x = (x0 + x1) / 2 - span / 2 + w                                  # left edge of first slot
    centres, outers = [], []
    for r in radii:
        cx, cy = x + r, Y_COIN_WALL - SIDE * (r + w - 0.2)
        centres.append((cx, cy, r))
        outers.append(bd.Pos(cx, cy, z0) * bd.Cylinder(r + w, z1 - z0, align=up))
        x = cx + r + w
    y_back = SIDE * min(SIDE * cy for _, cy, _ in centres)
    blocks = [box_between((X_DIV3, X_REAR_IN + 5), toward_wall(y_back, SIDE), (z0, z1))]
    # square the end rings' front corners into the cross divider and the rear wall
    for (cx, cy, r), xs in ((centres[0], (X_DIV3, centres[0][0])),
                            (centres[-1], (centres[-1][0], X_REAR_IN + 5))):
        blocks.append(box_between(xs, tuple(sorted((cy, cy - SIDE * (r + w)))), (z0, z1)))
    holder = outers[0]
    for piece in outers[1:] + blocks:                 # one by one: a Compound fuse leaves
        holder = holder + piece                       # overlapping solids unmerged
    holder = holder & mid_wall(z0, z1)
    bores, mouths = [], []
    for cx, cy, r in centres:
        bores.append(bd.Pos(cx, cy, z0 - 1) * bd.Cylinder(r, z1 - z0 + 2, align=up))
        mouth = COIN_OPENING * 2 * r
        mouths.append(box_between((cx - mouth / 2, cx + mouth / 2),
                                  toward_wall(cy, -SIDE), (z0 - 1, z1 + 1)))
    holder = holder - bores - mouths
    assert len(holder.solids()) == 1, f"coin holder is {len(holder.solids())} solids"
    return holder.solids()[0]


def one_solid(shape, name):
    solids = shape.solids()
    assert len(solids) == 1, f"{name} is {len(solids)} solids"
    return solids[0]


def ledge_rim():
    """The rim on the ledges (bg.ledge_block), whole across the opening, in the tray's frame."""
    return bd.Pos(0, 0, -Z_BASE) * bg.ledge_block(LEDGE_GAP, FIT_CLEARANCE, Z_BASE + TOTAL_HEIGHT,
                                                  rear=FIT_CLEARANCE - 0.02)   # flush with the band


def tab_notches():
    return bd.Pos(0, 0, -Z_BASE) * bg.strip_tab_notches(LEDGE_GAP, Z_BASE + TOTAL_HEIGHT)


def outer_body():
    """The tub up to the throat, then a band flaring out at 45 deg to the cavity; the strip
    relief cut from both sides, and the rim on the ledges."""
    band = TUB.flare(Z_CHAMFER, TOTAL_HEIGHT) & bin_clip()
    body = TUB.loft(0.0, Z_CHAMFER) + band - relief()
    return one_solid(body.fuse(ledge_rim()).clean(), "outer body")


def notch_tool():
    x1 = inner_box(TOTAL_HEIGHT)[0] + 6
    tool = box_between((-BIG, x1), (-NOTCH_WIDTH / 2, NOTCH_WIDTH / 2),
                       (TOTAL_HEIGHT - NOTCH_DEPTH, TOTAL_HEIGHT + 5))
    bottom = tool.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0]
    return tool.fillet(NOTCH_RADIUS, bottom)


def fillet_rim(shape):
    # along the strip relief the rim is one wall thickness wide: two rounds of half of it
    # would meet in a full round, which the kernel refuses
    return bg.fillet_top(shape, TOTAL_HEIGHT, min(RIM_FILLET, 0.45 * WALL_THICKNESS))


def bed_trim(shape):
    """Trim the rear of the band's top to fit a BED_SIZE bed (the rear band is the wide one:
    the rear wall leans 17 deg and rounds over above the throat). Usually nothing to trim."""
    bb = shape.bounding_box()
    if bb.size.X <= BED_SIZE - 1:
        return shape
    x1 = bb.min.X + BED_SIZE - 1
    return one_solid(shape & box_between((-BIG, x1), (-BIG, BIG), (-1, BIG)), "bed trim")


def tray_shell():
    """Outer body minus the whole cavity: walls, floor, band, ledge rim, strip relief, latch
    notch, rim fillet, bed trim; then the tabs' notches (after the fillet: the hooks behind them
    are too thin to round)."""
    body = outer_body() - cavity(FLOOR_THICKNESS, TOTAL_HEIGHT + 2) - notch_tool()
    return one_solid(bed_trim(fillet_rim(body.solids()[0])) - tab_notches(), "tray shell")


# ---------------------------------------------------------------- mats
def bay_floor_face(name):
    xr, yr = BAYS[name]
    air = cavity(FLOOR_THICKNESS, FLOOR_THICKNESS + 1)          # the floor, the strip relief cut
    region = bd.Pos(0, 0, -FLOOR_THICKNESS) * air.faces().sort_by(bd.Axis.Z)[0]
    rect = bd.Pos((xr[0] + xr[1]) / 2, (yr[0] + yr[1]) / 2) * bd.Rectangle(
        xr[1] - xr[0], yr[1] - yr[0]).face()
    face = region & rect
    half = RELIEF_WIDTH / 2 + WALL_THICKNESS
    for side, y_out in RELIEF_SIDES:
        yb = y_boss(y_out)
        y0, y1 = (yb, BIG) if side > 0 else (-BIG, -yb)
        face = face - (bd.Pos(RELIEF_X, (y0 + y1) / 2) * bd.Rectangle(2 * half, y1 - y0).face())
    return face.faces()[0]


def mat(name, label, keyhole=False):
    """A TPU floor mat: 45 deg edge chamfer that clears the R3 floor fillet, chevron tread."""
    floor = bay_floor_face(name)
    bottom_in = INTERNAL_FILLET + MAT_CLEARANCE
    top_in = bottom_in - MAT_THICKNESS
    low = bd.offset(floor, -bottom_in, kind=bd.Kind.INTERSECTION).faces()[0]
    high = bd.Pos(0, 0, MAT_THICKNESS) * bd.offset(floor, -top_in, kind=bd.Kind.INTERSECTION).faces()[0]
    base = bd.loft([low, high], ruled=True)

    # chevron tread, clipped inside the top outline
    clip_face = bd.offset(floor, -(top_in + TREAD_MARGIN), kind=bd.Kind.INTERSECTION).faces()[0]
    # zigzag rows across the width (chevron columns about TREAD_COLUMN wide); only whole
    # rows, so no rib is cut off at a shallow angle at the front and rear edges
    bb = clip_face.bounding_box()
    n = max(1, round(bb.size.Y / TREAD_COLUMN))
    half_w = bb.size.Y / (2 * n)
    s = half_w * math.tan(math.radians(TREAD_ANGLE))
    d = TREAD_RIB
    ys = [bb.min.Y + k * half_w for k in range(2 * n + 1)]
    ribs = []
    rows = int((bb.size.X - s - d) // TREAD_PITCH) + 1
    x_start = bb.min.X + (bb.size.X - s - d - (rows - 1) * TREAD_PITCH) / 2
    for i in range(rows):
        x0 = x_start + i * TREAD_PITCH
        front = [(x0 + (s if k % 2 == 0 else 0.0), y) for k, y in enumerate(ys)]
        back = [(x + d, y) for x, y in reversed(front)]
        wire = bd.Wire.make_polygon([bd.Vector(x, y, MAT_THICKNESS) for x, y in front + back],
                                    close=True)
        ribs.append(bd.extrude(bd.Face(wire), amount=TREAD_HEIGHT, dir=(0, 0, 1)))
    clip = bd.extrude(bd.Pos(0, 0, MAT_THICKNESS) * clip_face, amount=TREAD_HEIGHT, dir=(0, 0, 1))
    tread = bd.Compound(ribs) & clip
    part = base + tread

    if keyhole:
        hole = bd.extrude(bd.Pos(0, 0, -1) * keyhole_face(MAT_CLEARANCE), amount=10, dir=(0, 0, 1))
        part = part - hole
    part = part.solids()[0] if len(part.solids()) == 1 else part
    from bd_materials import plastics
    part.material = plastics.tpu()
    part.color = MAT_COLOR
    part.label = label
    return part


# ---------------------------------------------------------------- models
@model
def armrest_tray():
    # the core: everything below the divider tops that is not a bay (dividers, bosses,
    # the R3 floor fillets), rounded on its own: OCCT will not round the divider tops
    # once the core is fused to the shell
    core = cavity(FLOOR_THICKNESS - 0.01, Z_DIV) - [pocket(n) for n in BAYS]

    # finger scoop in the side divider, over the middle of the trough
    x_scoop = (X_DIV1 + X_DIV3) / 2
    scoop = bd.Pos(x_scoop, Y_DIV2, Z_DIV) * bd.Rot(90, 0, 0) * bd.Cylinder(SCOOP_RADIUS, 4 * T2 + 2)
    core = (core - scoop).solids()[0]

    # R1 on the divider tops and the scoop; not where a top meets the drafted outer wall
    def is_wall(face):
        # the drafted walls are sloped planes or B-spline faces; divider sides are vertical
        # planes and the scoop and inside corners are cylinders
        if face.geom_type == bd.GeomType.CYLINDER:
            return False
        return face.geom_type != bd.GeomType.PLANE or abs(face.normal_at(face.center()).Z) > 1e-3

    table = edge_faces(core)
    rounds = []
    for f in core.faces():
        c = f.center()
        top = f.geom_type == bd.GeomType.PLANE and abs(c.Z - Z_DIV) < 1e-3 and f.normal_at(c).Z > 0.999
        scoop_face = (f.geom_type == bd.GeomType.CYLINDER
                      and abs(f.bounding_box().max.Z - Z_DIV) < 1e-3
                      and abs(f.bounding_box().size.Z - SCOOP_RADIUS) < 0.1)
        if top or scoop_face:
            for e in f.edges():
                others = [g for g in table[e] if g != f]
                if others and not any(is_wall(g) for g in others):
                    rounds.append(e)
    rounds = list(dict.fromkeys(rounds))
    core = core.fillet(DIVIDER_TOP_FILLET, rounds)
    body = tray_shell() + core

    # side-wall reliefs from outside
    if SIDE_RELIEFS:
        body = body - relief_tools()

    if INCLUDE_COIN_HOLDER:
        body = body + coin_rings()

    # USB keyhole through the floor of the main bay
    body = body - bd.extrude(bd.Pos(0, 0, -1) * keyhole_face(), amount=FLOOR_THICKNESS + 2,
                             dir=(0, 0, 1))

    assert len(body.solids()) == 1, f"tray is {len(body.solids())} solids"
    body = body.solids()[0]
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 0.01 and abs(bb.max.Z - TOTAL_HEIGHT) < 0.01, f"tray bounds {bb}"
    assert max(bb.size.X, bb.size.Y) < BED_SIZE, f"tray bounds {bb.size} over the bed"

    from bd_materials import plastics
    from bd_materials.processes import fdm
    body.material = plastics.petg(process=fdm(layer_height_mm=0.2))
    body.color = TRAY_COLOR
    body.label = "armrest_tray"
    return body


@model
def fit_test_ring():
    """The top of the tray's shell down past the strips: ledge rim, tab notches, strip relief,
    band, latch notch."""
    shell = tray_shell()
    z0 = FIT_RING_Z0
    ring = shell & box_between((-BIG, BIG), (-BIG, BIG), (z0, TOTAL_HEIGHT + 1))
    ring = bd.Pos(0, 0, -z0) * ring
    ring = ring.solids()[0] if len(ring.solids()) == 1 else ring
    from bd_materials import plastics
    from bd_materials.processes import fdm
    ring.material = plastics.petg(process=fdm(layer_height_mm=0.2))
    ring.color = TRAY_COLOR
    ring.label = "fit_test_ring"
    return ring


@model
def tpu_liner_mats():
    """The three mats as they lie in the tray, dropped to Z = 0 to print as one plate."""
    mats = [mat("front_bay", "mat_front_bay"),
            mat("main_bay", "mat_main_bay", keyhole=True),
            mat("trough", "mat_trough")]
    return bd.Compound(children=mats, label="tpu_liner_mats")


@model
def sorento_organizer_assembly():
    tray = armrest_tray().shape
    tray.label = "armrest_tray"
    mats = bd.Pos(0, 0, FLOOR_THICKNESS) * tpu_liner_mats().shape
    mats.label = "tpu_liner_mats"
    return bd.Compound(children=[tray, mats], label="sorento_organizer_assembly")


if __name__ == "__main__":
    fit_test_ring()
    armrest_tray()
    tpu_liner_mats()
    sorento_organizer_assembly()
