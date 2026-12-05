"""Removable dual-handle bento caddy organizer, Kia Sorento 2026 India spec (MQ4, RHD).

Concept 3 (`docs/references/Concept_Design_3.png`): an outer frame rests in the armrest bin
and holds two drafted bays one behind the other along the car. A removable bento sub-caddy
drops into each bay and rests on a 45 deg lip seat, its lip flush with the frame rim. Each
caddy carries a snap-in U-handle on a central spine; the handle folds flat below the rim so
the lid closes, or stands upright to lift the caddy out.

Sized to the scanned bin (`src/reference_bin_cavity/`, `docs/measurements.md` sections 9 and
11). The frame's walls lean like the bin's (front 5 deg, rear 17 deg, sides 2 deg) and it is
fitted `fit_clearance` inside the scanned cavity from its floor up to the throat; above the
throat a band flares out at 45 deg to the cavity (less the clearance), carried straight up
from where the walls start to curl over. Along the rear half both side walls step in, leaning
like the frame, to pass the slotted strips going down; the rear caddy is narrower than the
front one so that the frame keeps RIM_MIN of rim outside its lip there. The frame's rim rests
on the ledges under the bin's top, like the factory tray: on the wall step along the front
wall and the front half of the side walls, and on the strips' shelf along the rear half, out
to the walls above them less `ledge_gap`. Each strip's four tabs stand in notches in the rim,
and the rim behind each notch hangs in the tab's slot as a hook, which locates the frame. Its
top is `top_above_rim` (+1.5) above the top of the section table: the shelf rises to 190.9 at
the rear, and the rim over it must stay 3 mm thick. That is 1.3 mm over the front lip's crest
and under the side walls' (193.1-197.8); the clearance under the closed lid is not measured.
Each caddy's outer walls lean like the frame's; the walls facing the saddle lean `caddy_draft`.

Frame (mm, +Z up; each printed part modelled as it prints, lowest floor on Z = 0):
  -X  front of the car (latch notch)        +X  rear of the car (lid hinge)
  +Y  the car's right = driver's side in an RHD car
  Frame: X = Y = 0 on the bin's throat centre, as in the cavity model; its underside is
  Z_BASE above the bin's felt floor. Each caddy: X = Y = 0 on the centre of its rim outline.
`mirror_for_rhd` = 0 mirrors every part across the car's centre line for LHD (fitted to the
same bin).

Fits (CADDY_CLEARANCE = c): every caddy surface has a frame surface c away from it. Walls
and floor are c apart, and the frame's lip seat lies along the caddy's lip underside. So a
caddy rests on its lip with its floor c clear of the frame floor and its lip top flush with
the rim.

Z stack in the assemblies:
  0 ......... 2.5   frame floor
  3.0 ....... 65.0  caddy (floor down; lip top flush with the frame rim)
  55.4              handle pivot axis; a folded handle spans 54 - 62, 3 below the rim

Print `fit_test_ring` (the frame's top down past the strips) first: it should drop onto the
ledges with the tabs in its notches, level, its top `top_above_rim` above the section table's
top (192.5), i.e. at 194.0.
Process: FDM. Frame, caddies and handles in PETG/ABS, liners in TPU 95A, each printed as modelled.
Check: cad model dfm "$ID" --process printing --technology fdm --build-volume 256x256x256
"""

import math
import sys
from pathlib import Path

import build123d as bd
from cad import model
from cad.build123d import mechanism_state

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reference_bin_cavity"))
import bin_geometry as bg  # noqa: E402

# ---------------------------------------------------------------- parameters
TRAY_DEPTH = model.param("tray_depth", 65.0, min=45, max=110, unit="mm")
TOP_ABOVE_RIM = model.param("top_above_rim", 1.5, min=-5, max=5, unit="mm")
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0.5, max=4, unit="mm")
LEDGE_GAP = model.param("ledge_gap", 0.3, min=0.1, max=0.8, unit="mm")  # rim off the walls and tabs above the ledges
BED_SIZE = model.param("bed_size", 256.0, min=200, max=400, unit="mm")   # the part is capped 1 mm under it
FRONT_DRAFT = model.param("front_draft", 5.0, min=0, max=10, unit="deg")
REAR_DRAFT = model.param("rear_draft", 17.0, min=0, max=25, unit="deg")
SIDE_DRAFT = model.param("side_draft", 2.0, min=0, max=6, unit="deg")
WALL_THICKNESS = model.param("wall_thickness", 2.5, min=1.6, max=4, unit="mm")
FLOOR_THICKNESS = model.param("floor_thickness", 2.5, min=1.6, max=5, unit="mm")
CADDY_CLEARANCE = model.param("caddy_clearance", 0.5, min=0.2, max=1.5, unit="mm")
CADDY_DRAFT_DEG = model.param("caddy_draft", 3.5, min=0, max=8, unit="deg")   # the walls facing the saddle
CORNER_RADIUS = model.param("corner_radius", 13.0, min=8, max=25, unit="mm")
SADDLE_THICKNESS = model.param("saddle_thickness", 5.0, min=4.5, max=12, unit="mm")
FOLDING_HANDLE = model.param("folding_handle", 1, min=0, max=1)    # 1 = snap-in folding U-handle, 0 = fixed arch
HANDLE_OPEN_ANGLE_DEG = model.param("handle_open_angle", 90.0, min=0, max=90, unit="deg")
MIRROR_FOR_RHD = model.param("mirror_for_rhd", 1, min=0, max=1)    # 1 = RHD, 0 = LHD
MAT_THICKNESS = model.param("mat_thickness", 1.6, min=1.0, max=3.0, unit="mm")
MAT_CLEARANCE = model.param("mat_clearance", 0.4, min=0.2, max=1.5, unit="mm")

# Features (fixed by the brief; edit here if needed)
RING_FROM_Z = bg.THROAT_Z - 3.0             # fit_test_ring: from here (bin height, under the strips) up
RIM_MIN = 2.5                               # frame rim outside each caddy's lip recess, at least: more
                                            # than 2 x RIM_FILLET, or its two rounds meet
RIM_FILLET = 1.0
LIP_WIDTH, LIP_THICKNESS = 2.5, 1.8         # caddy resting lip; its underside a chamfer of 45 deg or steeper
LATCH_NOTCH = (36.0, 10.0, 3.5)             # width, depth, bottom corner radius (frame front)
LATCH_REACH = 6.0                           # notch reaches this far inside the frame wall
THUMB_NOTCH = (28.0, 6.0)                   # chord, depth: caddy rim, -Y end
WIRE_CHANNEL = (14.0, 14.0)                 # width, depth: caddy rim, +Y end, over the end pocket
CABLE_HOLE = (22.0, 10.0)                   # oval in the end pocket floor
CABLE_XY = (-33.0, 64.0)                    # caddy frame: wire channel x, cable hole centre
FRAME_CABLE_SLOT = (30.0, 16.0)             # frame floor, under each caddy's cable hole
LIGHTEN_SLOT = (80.0, 30.0)                 # frame floor ovals, two per bay
LIGHTEN_XY = (28.0, -25.0)                  # +-x from the caddy floor's centre, y from the caddy centre
INTERNAL_FILLET = 2.5                       # caddy floor-to-wall and divider corners
SPINE_SLOT = 9.0                            # slot between the spine's two walls
END_POCKET = {"left": 55.0, "right": 39.5}  # end pocket length, at mid depth (right: the most
                                            # its narrower caddy leaves the handle's rest pads)

# Folding handle (Part D): drawn about its pivot axis (the Y axis), upright along +X
HANDLE_WIDTH = 72.0                         # outside the legs
HANDLE_HEIGHT = 34.0                        # pivot axis to the top of the grip
HANDLE_T = 6.0                              # section in the handle's plane (flexes to snap in)
HANDLE_D = 8.0                              # section across it (printed thickness)
HANDLE_TIP = 4.0                            # leg past the pivot axis
HANDLE_ARCH_R = (9.0, 4.0)                  # outer, inner corner radii of the U
HANDLE_FILLET, HANDLE_BED_CHAMFER = 2.5, 1.2
PIN_D, PIN_L, PIN_RADIAL_CLEAR, PIN_CHAMFER = 4.0, 3.0, 0.2, 0.6
AXIAL_PLAY = 0.4                            # each leg to its trunnion post
BORE_EXTRA = 0.5                            # bore deeper than the pin
POST_T = 5.0                                # trunnion post, along Y
POST_ABOVE_BORE = 2.8
FOLDED_BELOW_RIM = 3.0
REST_GAP = 0.2                              # folded legs above their rest pads
FIXED_HANDLE = (14.0, 65.0, 8.0, 6.0)       # fixed arch: grip width, span, grip depth, end posts

EXPLODE_GAP = 55.0                          # exploded view: caddy floors above the frame rim

FRAME_COLOR = "#232528"
CADDY_COLOR = "#36393F"
HANDLE_COLOR = "#4B5563"
MAT_COLOR = "#141414"

BIG = 400.0
SIDES = ("left", "right")                   # left = front bay (-X), right = rear bay (+X)

# ---------------------------------------------------------------- derived numbers
RHD = bool(MIRROR_FOR_RHD)
FOLDING = bool(FOLDING_HANDLE)
Z_TOP = TRAY_DEPTH                                  # frame rim = caddy lip top
Z_BASE = bg.RIM_Z + TOP_ABOVE_RIM - TRAY_DEPTH      # bin height of the frame's underside
Z_CHAMFER = bg.THROAT_Z - Z_BASE                    # frame tub top at the throat; the band above
assert Z_BASE >= 1.0, "tray_depth reaches the bin floor"
assert 0 < Z_CHAMFER < Z_TOP - 2, "the frame's top must be above the throat"
T_FRONT, T_REAR, T_SIDE, T_CADDY = (math.tan(math.radians(a)) for a in
                                    (FRONT_DRAFT, REAR_DRAFT, SIDE_DRAFT, CADDY_DRAFT_DEG))
TANS = (T_FRONT, T_REAR, T_SIDE, T_SIDE)
# Built in the RHD layout; for LHD against the mirrored bin, so that `handed` (which mirrors
# the finished parts) lands them in the real bin.
BIN_MIRROR = not RHD
TUB = bg.DraftedBox(*bg.fit_box(Z_BASE, bg.THROAT_Z, TANS, FIT_CLEARANCE, mirror=BIN_MIRROR),
                    z_ref=Z_CHAMFER, tans=TANS, radius=CORNER_RADIUS)
FIT_RING_Z0 = RING_FROM_Z - Z_BASE
assert FIT_RING_Z0 > FLOOR_THICKNESS, "the fit ring reaches the frame's floor"


def relief_top(x, side):
    """|y| of the frame's strip relief at its top, at x, its front taper included."""
    x0 = bg.STRIP_FRONT_X - FIT_CLEARANCE
    d = bg.strip_line_d(max(x, x0)) + FIT_CLEARANCE - max(0.0, x0 - x) / bg.STRIP_RELIEF_TAPER
    return side * bg.strip_y(d, x, side, BIN_MIRROR)


# The frame's outside at its top: the band, cut to the cavity carried up from a row under the
# curl, less the clearance (bin_clip); along the rear half, the strip relief.
CLIP_GAP = FIT_CLEARANCE - 0.02
_BX_FRONT, _BX_REAR, _BLEFT, _BRIGHT = bg.walls(bg.band_clip_z(Z_BASE + Z_TOP), BIN_MIRROR)


def outer_top_y(x, side):
    """|y| of the frame's outside at its top on `side`, at x."""
    y = _BRIGHT(x) - CLIP_GAP if side > 0 else -(_BLEFT(x) + CLIP_GAP)
    return min(y, relief_top(x, side))


CC = CADDY_CLEARANCE
Z_SEAT = FLOOR_THICKNESS + CC                       # caddy underside in the frame
HC = Z_TOP - Z_SEAT                                 # caddy height, 62
LIP_Z = HC - LIP_THICKNESS                          # lip's outer edge, bottom
Z_MID_FRAME = (FLOOR_THICKNESS + Z_TOP) / 2

# Bays at the rim: the frame's inside split by the saddle, placed so that the two bays are
# equally long half-way down (the rear wall leans 17 deg, the front 5 deg).
_XF, _XR, _YL, _YR = TUB.bounds(Z_TOP, WALL_THICKNESS)
_XFM, _XRM, _, _ = TUB.bounds(Z_MID_FRAME, WALL_THICKNESS)
X_SADDLE = (_XFM + _XRM) / 2                       # saddle centre plane
S2 = SADDLE_THICKNESS / 2                           # (at the rim; it thickens downward)
CADDY_R = CORNER_RADIUS - WALL_THICKNESS - CC       # caddy corner radius at the rim
_BAYS_TOP = {"left": (_XF, X_SADDLE - S2), "right": (X_SADDLE + S2, _XR)}
CADDY_TANS = {"left": (T_FRONT, T_CADDY, T_SIDE, T_SIDE), "right": (T_CADDY, T_REAR, T_SIDE, T_SIDE)}
CADDY_XY = {}                                       # caddy origin (rim outline centre) in the frame
CADDY = {}                                          # each caddy's outside, in its own frame
# Each caddy fills its bay, less CC, except that its lip recess (the rim outline grown by the
# lip and CC) keeps RIM_MIN inside the frame's outside at the top: the wall and the lip are as
# wide, so the rim outside the recess is what the band adds, ~0.5 mm at the front, and along the
# strip relief nothing. That shortens the front caddy at its front, and narrows the rear one.
_IN = RIM_MIN + LIP_WIDTH + CC
for _side in SIDES:
    _x0 = max(_BAYS_TOP[_side][0] + CC, _BX_FRONT + CLIP_GAP + _IN)
    _x1 = min(_BAYS_TOP[_side][1] - CC, _BX_REAR - CLIP_GAP - _IN)
    _ends = (_x0 - LIP_WIDTH - CC, _x1 + LIP_WIDTH + CC)
    _y0 = max(_YL + CC, max(-outer_top_y(x, -1) for x in _ends) + _IN)
    _y1 = min(_YR - CC, min(outer_top_y(x, 1) for x in _ends) - _IN)
    CADDY_XY[_side] = ((_x0 + _x1) / 2, (_y0 + _y1) / 2)
    _h, _w = (_x1 - _x0) / 2, (_y1 - _y0) / 2
    CADDY[_side] = bg.DraftedBox(-_h, _h, -_w, _w, z_ref=HC, tans=CADDY_TANS[_side], radius=CADDY_R)
# where the lip underside meets the wall: just over 45 deg on the most-drafted wall (its
# corners included), steeper elsewhere
Z_CHAMF = HC - 1.03 * (LIP_THICKNESS + LIP_WIDTH) / (1 - max(max(t) for t in CADDY_TANS.values()))
assert SADDLE_THICKNESS - 2 * LIP_WIDTH + 2 * CC > 0.5, "the two caddies' lips would meet over the saddle"

# handle and spine (caddy frame)
HANDLE_IN = HANDLE_WIDTH / 2 - HANDLE_T             # legs' inner faces at -+30
PIN_BORE = PIN_D + 2 * PIN_RADIAL_CLEAR             # 4.4
AXIS_UP = PIN_D / 2 * math.sin(math.radians(45))  # pivot axis above the handle's bed face: the
                                                    # pins' flat lies on the plate, the rest of them 45 deg up
Z_PIVOT = HC - FOLDED_BELOW_RIM - (HANDLE_D - AXIS_UP)
POST_OUT = HANDLE_IN - AXIAL_PLAY                   # 29.6
POST_IN = POST_OUT - POST_T
POST_TOP = Z_PIVOT + PIN_BORE / 2 + POST_ABOVE_BORE
# how far below the axis the leg tip's corners reach while the handle turns from 0 to 90 deg
TIP_SWEEP = max(-(x * math.sin(math.radians(a)) + z * math.cos(math.radians(a)))
                for a in range(91) for x, z in ((-HANDLE_TIP, -AXIS_UP), (-HANDLE_TIP, HANDLE_D - AXIS_UP)))
Z_DIV = Z_PIVOT - TIP_SWEEP - 1.0                   # spine and divider tops
SPINE_HALF = SPINE_SLOT / 2 + WALL_THICKNESS        # 7: a 14 mm spine
assert POST_TOP < HC - 1.0, "trunnion posts stand above the rim"
assert FOLDED_BELOW_RIM > 0
assert all(CADDY[s].bounds(Z_PIVOT, WALL_THICKNESS)[1] > HANDLE_HEIGHT + 2 for s in SIDES), \
    "a folded handle does not fit inside the caddy"


def caddy_inner(side, z):
    """(x_front, x_rear, y_left, y_right) of a caddy's cavity at height z (caddy frame)."""
    return CADDY[side].bounds(z, WALL_THICKNESS)


Z_MID = (FLOOR_THICKNESS + Z_DIV) / 2


def divider_y(side, pocket_length):
    """Centre of the cross divider that leaves an end pocket this long (at mid depth) at +Y."""
    return caddy_inner(side, Z_MID)[3] - pocket_length - WALL_THICKNESS / 2


# the right caddy's spine stops at its end pocket: it must still carry the handle's rest pads
assert divider_y("right", END_POCKET["right"]) + WALL_THICKNESS / 2 >= HANDLE_WIDTH / 2, (
    "right end pocket too long: the folded handle's rest pads overhang it; at most "
    f"{caddy_inner('right', Z_MID)[3] - HANDLE_WIDTH / 2:.1f} mm "
    f"(caddy widths: left {CADDY['left'].top[3] - CADDY['left'].top[2]:.1f}, "
    f"right {CADDY['right'].top[3] - CADDY['right'].top[2]:.1f})")


def handed_y(y):
    """A frame y of the RHD layout, where it lands in the finished (handed) part."""
    return y if RHD else -y


# ---------------------------------------------------------------- helpers
def rrect(length, width, radius, z=0.0):
    return bd.Pos(0, 0, z) * bd.RectangleRounded(length, width, radius).face()


def box_between(x, y, z):
    return bd.Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * bd.Box(
        x[1] - x[0], y[1] - y[0], z[1] - z[0])


def y_cylinder(r, y0, y1, x, z):
    """A cylinder on an axis along Y, from y0 to y1."""
    lo, hi = sorted((y0, y1))
    return bd.Pos(x, (lo + hi) / 2, z) * bd.Rot(90, 0, 0) * bd.Cylinder(r, hi - lo)


def stadium_cut(length, width, x, y, z0, z1, along_y=False):
    face = bd.SlotOverall(length, width, rotation=90 if along_y else 0).face()
    return bd.extrude(bd.Pos(x, y, z0) * face, amount=z1 - z0, dir=(0, 0, 1))


def u_notch(width, depth, z_top, x, y_range):
    """A round-bottomed U channel down from z_top, through a wall that runs along X."""
    r = width / 2
    zc = z_top - depth + r
    return (y_cylinder(r, *y_range, x, zc)
            + box_between((x - r, x + r), y_range, (zc, z_top + 10)))


def handed(shape):
    """The RHD layout as drawn, or its mirror image across the car's centre line for LHD."""
    return shape if RHD else bd.mirror(shape, bd.Plane.XZ)


def one_solid(shape, name):
    solids = shape.solids()
    assert len(solids) == 1, f"{name} is {len(solids)} solids"
    return solids[0]


def finish(part, label, color, material=None):
    part.label = label
    part.color = color
    if material is not None:
        part.material = material
    return part


def fdm(tpu=False):
    from bd_materials import plastics
    from bd_materials.processes import fdm as fdm_process
    make = plastics.tpu if tpu else plastics.petg
    return make(process=fdm_process(layer_height_mm=0.2))


def fillet_top(shape, z, radius):
    """bg.fillet_top: round the edges of the faces at height z, edge by edge where all at once
    fails (the frame's rim outside its lip recesses is only ~2.5 mm wide in places)."""
    return bg.fillet_top(shape, z, radius)


# ---------------------------------------------------------------- caddy envelope (shared by the fit)
def tub(side, z, grow=0.0):
    return CADDY[side].section(z, -grow)


def lip(side, z, grow=0.0):
    """The lip outline (the rim outline grown by the lip width), at height z."""
    return CADDY[side].section(HC, -(LIP_WIDTH + grow), at=z)


def caddy_envelope(side, grow=0.0, top=None):
    """A caddy's outside: drafted tub, lip underside, lip; caddy frame.

    With grow = CADDY_CLEARANCE it is the air of a frame bay: every wall moved out by the
    clearance and the lip seat moved up by it too, which slides the seat along the caddy's
    lip underside, so the caddy rests there with its floor the clearance up.
    """
    top = HC if top is None else top
    lift = grow
    return bd.loft([tub(side, -lift, grow), tub(side, Z_CHAMF + lift, grow), lip(side, LIP_Z + lift, grow),
                    lip(side, top, grow)], ruled=True)


# ---------------------------------------------------------------- outer frame (Part A)
def bin_clip():
    """The scanned bin less the clearance, in the frame's frame, carried straight up from a row
    under the curl (bg.band_clip_z): the band above the throat is cut to it."""
    return bd.Pos(0, 0, -Z_BASE) * bg.cavity_loft(bg.THROAT_Z - 1, bg.band_clip_z(Z_BASE + Z_TOP),
                                                  grow=-(FIT_CLEARANCE - 0.02), extend=40,
                                                  mirror=BIN_MIRROR)


def relief():
    """The strip relief in the frame's frame, leaning like its side walls."""
    return bd.Pos(0, 0, -Z_BASE) * bg.strip_relief(
        FIT_CLEARANCE, Z_BASE - 2, Z_BASE + Z_TOP + 4, tan=T_SIDE, z_ref=Z_BASE + Z_TOP,
        mirror=BIN_MIRROR)


def frame_outer():
    """The drafted tub up to the throat, then a band flaring out at 45 deg to the cavity; the
    strip relief cut from both sides, and the rim on the ledges (bg.ledge_block, whole across
    the opening: the bays are cut from it)."""
    band = TUB.flare(Z_CHAMFER, Z_TOP) & bin_clip()
    body = TUB.loft(0.0, Z_CHAMFER) + band - relief()
    rim = bd.Pos(0, 0, -Z_BASE) * bg.ledge_block(LEDGE_GAP, FIT_CLEARANCE, Z_BASE + Z_TOP,
                                                 rear=CLIP_GAP, mirror=BIN_MIRROR)
    return one_solid(body.fuse(rim).clean(), "frame outer")


def tab_notches():
    return bd.Pos(0, 0, -Z_BASE) * bg.strip_tab_notches(LEDGE_GAP, Z_BASE + Z_TOP, mirror=BIN_MIRROR)


def bay_air():
    out = []
    for side in SIDES:
        x, y = CADDY_XY[side]
        out.append(bd.Pos(x, y, Z_SEAT) * caddy_envelope(side, grow=CC, top=HC + 5))
    return out


def latch_notch_frame():
    w, depth, r = LATCH_NOTCH
    x1 = TUB.bounds(Z_TOP, WALL_THICKNESS)[0] + LATCH_REACH
    tool = box_between((-BIG, x1), (-w / 2, w / 2), (Z_TOP - depth, Z_TOP + 5))
    return tool.fillet(r, tool.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0])


def wire_notches_frame():
    """A U notch through the frame's +Y rim behind each caddy's wire channel."""
    w, depth = WIRE_CHANNEL
    out = []
    for side in SIDES:
        x, y = CADDY_XY[side]
        y_range = (y + CADDY[side].top[3] - 1, BIG)
        out.append(u_notch(w + 2 * CC, depth, Z_TOP, x + CABLE_XY[0], y_range))
    return out


def saddle_relief():
    """Clears the saddle top between the two lip recesses down to the seat top, so no thin
    cusp is left standing between the recesses' rounded corners: each half as wide as its own
    caddy's recess (the rear one is narrower, along the strip relief)."""
    reach = S2 - LIP_WIDTH + CADDY_R + LIP_WIDTH + CC
    halves = []
    for side, xs in (("left", (X_SADDLE - reach, X_SADDLE + 0.01)), ("right", (X_SADDLE, X_SADDLE + reach))):
        y = CADDY_XY[side][1]
        y0, y1 = y + CADDY[side].top[2] - LIP_WIDTH - CC, y + CADDY[side].top[3] + LIP_WIDTH + CC
        halves.append(box_between(xs, (y0, y1), (Z_SEAT + LIP_Z + CC, Z_TOP + 1)))
    return halves[0] + halves[1]


def bed_trim(shape):
    """Trim the rear of the band's top to fit a BED_SIZE bed (the rear band is the wide one:
    the rear wall leans 17 deg and rounds over above the throat). Usually nothing to trim."""
    bb = shape.bounding_box()
    if bb.size.X <= BED_SIZE - 1:
        return shape
    x1 = bb.min.X + BED_SIZE - 1
    return one_solid(shape & box_between((-BIG, x1), (-BIG, BIG), (-1, BIG)), "bed trim")


def frame_shell(wire=True):
    air = bay_air()
    body = frame_outer() - (air[0] + air[1]) - saddle_relief() - latch_notch_frame()
    if wire:
        body = body - wire_notches_frame()
    body = one_solid(body, "frame shell")
    body = bed_trim(fillet_top(body, Z_TOP, RIM_FILLET))
    # the tabs' notches after the fillet: the hooks behind them are too thin to round
    return one_solid(body - tab_notches(), "frame shell")


def frame_floor_cuts():
    z = (-1.0, FLOOR_THICKNESS + 1)
    cuts = []
    for side in SIDES:
        xc, yc = CADDY_XY[side]
        xf, xr, _, _ = CADDY[side].bounds(0.0)          # the caddy's floor, centred on it
        xm = xc + (xf + xr) / 2
        for dx in (-LIGHTEN_XY[0], LIGHTEN_XY[0]):
            cuts.append(stadium_cut(*LIGHTEN_SLOT, xm + dx, yc + LIGHTEN_XY[1], *z, along_y=True))
        cuts.append(stadium_cut(*FRAME_CABLE_SLOT, xc + CABLE_XY[0], yc + CABLE_XY[1], *z))
    return cuts


# ---------------------------------------------------------------- caddies (Parts B, C)
def cavity(side, z0, z1):
    return CADDY[side].loft(z0, z1, WALL_THICKNESS)


def mid_wall(side, z0, z1):
    """The caddy outline through the middle of its wall: clips what is fused to the wall."""
    return CADDY[side].loft(z0, z1, WALL_THICKNESS / 2)


def pockets(side):
    """Each compartment as an (x range, y range) in the caddy frame, RHD as drawn.

    The handle folds toward +X, over the full-length bay on that side.
    """
    s, t = SPINE_SLOT / 2, WALL_THICKNESS / 2
    yd = divider_y(side, END_POCKET[side])
    if side == "left":
        return {
            "spine_slot": ((-s, s), (-BIG, BIG)),
            "sunglasses_bay": ((SPINE_HALF, BIG), (-BIG, BIG)),
            "accessory_bay": ((-BIG, -SPINE_HALF), (-BIG, yd - t)),
            "end_pocket": ((-BIG, -SPINE_HALF), (yd + t, BIG)),
        }
    return {
        "spine_slot": ((-s, s), (-BIG, yd - t)),
        "side_bay_fold": ((SPINE_HALF, BIG), (-BIG, yd - t)),
        "side_bay": ((-BIG, -SPINE_HALF), (-BIG, yd - t)),
        "end_pocket": ((-BIG, BIG), (yd + t, BIG)),
    }


def edge_faces(shape):
    table = {}
    for f in shape.faces():
        for e in f.edges():
            table.setdefault(e, []).append(f)
    return table


def is_tangent(edge, faces):
    if len(faces) != 2:
        return False
    p = edge.center()
    return abs(faces[0].normal_at(p).dot(faces[1].normal_at(p))) > 0.999


def pocket_air(full, xr, yr):
    """One compartment's air from the floor to above the divider tops, its floor edges and
    inside corners rounded (INTERNAL_FILLET). `full` is the caddy's whole cavity: the pockets
    and the air above the dividers are cut from one loft, so their walls are one surface."""
    air = one_solid(full & box_between(xr, yr, (FLOOR_THICKNESS - 1, Z_DIV + 1)), "pocket")
    rounds = [e for e, fs in edge_faces(air).items()
              if e.bounding_box().min.Z < Z_DIV + 1 - 1e-3 and not is_tangent(e, fs)]
    return air.fillet(INTERNAL_FILLET, rounds)


def trunnion_posts():
    """Two posts across the spine, between the handle's legs, each with a pin bore."""
    posts = []
    for sy in (-1, 1):
        y = tuple(sorted((sy * POST_IN, sy * POST_OUT)))
        post = box_between((-SPINE_HALF, SPINE_HALF), y, (FLOOR_THICKNESS - 0.01, POST_TOP))
        posts.append(fillet_top(post, POST_TOP, 2.0))
    return posts


def pin_bores():
    depth = PIN_L + BORE_EXTRA
    return [y_cylinder(PIN_BORE / 2, sy * (POST_OUT + 1), sy * (POST_OUT - depth), 0.0, Z_PIVOT)
            for sy in (-1, 1)]


def rest_pads():
    """Pads on the fold-side spine wall under the folded legs."""
    z1 = Z_PIVOT - AXIS_UP - REST_GAP
    return [box_between((SPINE_SLOT / 2, SPINE_HALF),
                        tuple(sorted((sy * (POST_OUT - 0.01), sy * HANDLE_WIDTH / 2))), (Z_DIV - 0.01, z1))
            for sy in (-1, 1)]


def fixed_arch():
    """Low fixed carry handle: a grip flush with the rim over a pointed (45 deg) finger arch."""
    w, span, grip, post = FIXED_HANDLE
    block = box_between((-w / 2, w / 2), (-span / 2 - post, span / 2 + post),
                        (FLOOR_THICKNESS - 0.01, HC))
    apex = HC - grip
    base = apex - span / 2
    pts = [(-span / 2, base - 10), (span / 2, base - 10), (span / 2, base), (0.0, apex),
           (-span / 2, base)]
    window = bd.Face(bd.Wire.make_polygon([bd.Vector(-w, y, z) for y, z in pts], close=True))
    window = bd.extrude(window, amount=2 * w, dir=(1, 0, 0))
    return one_solid(block - window, "fixed arch")


def caddy_cuts(side):
    """Rim notches and the cable hole, caddy frame, RHD as drawn."""
    _, half_l, _, half_w = CADDY[side].top
    cuts = []
    out = half_w + LIP_WIDTH + 5
    inside = half_w - WALL_THICKNESS - 1
    # lid-latch relief under the frame's notch: the front caddy's front end only (each caddy
    # is shaped to its own end of the bin, so they no longer turn around)
    if side == "left":
        w, depth, r = LATCH_NOTCH
        x_in = caddy_inner(side, HC - depth)[0] + 1          # 1 mm into the air at its bottom
        tool = box_between((-half_l - LIP_WIDTH - 5, x_in), (-w / 2 - CC, w / 2 + CC), (HC - depth, HC + 5))
        cuts.append(tool.fillet(r + CC, tool.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0]))
    # thumb notch: a shallow circular dip in the -Y end rim
    chord, sag = THUMB_NOTCH
    rt = ((chord / 2) ** 2 + sag ** 2) / (2 * sag)
    cuts.append(y_cylinder(rt, -out, -inside, 0.0, HC - sag + rt))
    # wire channel in the +Y end rim over the end pocket, and the cable hole in its floor
    cuts.append(u_notch(WIRE_CHANNEL[0], WIRE_CHANNEL[1], HC, CABLE_XY[0], (inside, out)))
    cuts.append(stadium_cut(*CABLE_HOLE, *CABLE_XY, -1.0, FLOOR_THICKNESS + 1))
    return cuts


def caddy_body(side):
    full = cavity(side, FLOOR_THICKNESS, HC + 5)
    body = caddy_envelope(side) - (full & box_between((-BIG, BIG), (-BIG, BIG), (Z_DIV, HC + 6)))
    body = body - [pocket_air(full, *xy) for xy in pockets(side).values()]
    body = one_solid(body, "caddy shell")
    if FOLDING:
        body = body.fuse(*trunnion_posts(), *rest_pads()).clean()
    else:
        body = body.fuse(fixed_arch() & mid_wall(side, 0, HC)).clean()
    body = body - caddy_cuts(side)
    if FOLDING:
        body = body - pin_bores()
    body = fillet_top(one_solid(body, f"sub caddy {side}"), HC, RIM_FILLET)
    size = body.bounding_box().size
    xf, xr, _, _ = CADDY[side].top
    assert abs(size.X - (xr - xf + 2 * LIP_WIDTH)) < 0.01 and abs(size.Z - HC) < 0.01, size
    return body


# ---------------------------------------------------------------- folding handle (Part D)
def u_face():
    """The handle's outline in its own plane: pivot axis on the Y axis, grip toward +X."""
    w, h, t = HANDLE_WIDTH, HANDLE_HEIGHT, HANDLE_T
    outer = bd.Pos((h - HANDLE_TIP) / 2, 0) * bd.Rectangle(h + HANDLE_TIP, w)
    outer = bd.fillet(outer.vertices().group_by(bd.Axis.X)[-1], HANDLE_ARCH_R[0])
    x_in = h - t
    inner = bd.Pos((x_in - HANDLE_TIP - 1) / 2, 0) * bd.Rectangle(x_in + HANDLE_TIP + 1, 2 * HANDLE_IN)
    inner = bd.fillet(inner.vertices().group_by(bd.Axis.X)[-1], HANDLE_ARCH_R[1])
    faces = (outer - inner).faces()
    assert len(faces) == 1, f"handle outline is {len(faces)} faces"
    return faces[0]


def handle_axis_frame():
    """The handle about its pivot axis (Y), legs along +X, its bed face AXIS_UP below the axis."""
    d = HANDLE_D
    body = bd.extrude(bd.Pos(0, 0, -AXIS_UP) * u_face(), amount=d, dir=(0, 0, 1))
    body = fillet_top(body, d - AXIS_UP, HANDLE_FILLET)
    bottom = [f for f in body.faces().filter_by(bd.Axis.Z) if abs(f.center().Z + AXIS_UP) < 1e-4]
    body = body.chamfer(HANDLE_BED_CHAMFER, None, list(dict.fromkeys(e for f in bottom for e in f.edges())))
    pins = []
    for sy in (-1, 1):
        pin = y_cylinder(PIN_D / 2, sy * (HANDLE_IN + 1), sy * (HANDLE_IN - PIN_L), 0.0, 0.0)
        tip = [e for e in pin.edges() if abs(e.center().Y - sy * (HANDLE_IN - PIN_L)) < 1e-4]
        pin = pin.chamfer(PIN_CHAMFER, None, tip)
        pin = pin - box_between((-5, 5), (-BIG, BIG), (-5, -AXIS_UP))     # flat on the bed
        pins.append(pin)
    return one_solid(body.fuse(*pins).clean(), "folding handle")


# ---------------------------------------------------------------- liners (Part E)
HATCH_PITCH, HATCH_RIB, HATCH_HEIGHT, HATCH_MARGIN = 6.0, 1.0, 0.4, 1.5


def pocket_floor(side, xr, yr):
    """A compartment's floor outline (unrounded), moved down to Z = 0."""
    region = bd.Pos(0, 0, -FLOOR_THICKNESS) * tub(side, FLOOR_THICKNESS, -WALL_THICKNESS)
    rect = bd.Pos((xr[0] + xr[1]) / 2, (yr[0] + yr[1]) / 2) * bd.Rectangle(xr[1] - xr[0], yr[1] - yr[0]).face()
    return (region & rect).faces()[0]


def mat_shape(side, xr, yr, hole):
    """A TPU mat on Z = 0: 45 deg edge clear of the R2.5 floor fillet, raised diagonal hatch."""
    floor = pocket_floor(side, xr, yr)
    bottom_in = INTERNAL_FILLET + MAT_CLEARANCE
    top_in = bottom_in - MAT_THICKNESS
    low = bd.offset(floor, -bottom_in, kind=bd.Kind.INTERSECTION).faces()[0]
    high = bd.Pos(0, 0, MAT_THICKNESS) * bd.offset(floor, -top_in, kind=bd.Kind.INTERSECTION).faces()[0]
    base = bd.loft([low, high], ruled=True)

    clip = bd.offset(floor, -(top_in + HATCH_MARGIN), kind=bd.Kind.INTERSECTION).faces()[0]
    c = clip.center()
    reach = clip.bounding_box().diagonal / 2 + HATCH_PITCH
    n = int(reach // HATCH_PITCH) + 1
    strips = []
    for angle in (45, -45):
        for k in range(-n, n + 1):
            strips.append(bd.Pos(c.X, c.Y) * bd.Rot(0, 0, angle) * bd.Pos(0, k * HATCH_PITCH)
                          * bd.Rectangle(2 * reach, HATCH_RIB))
    grid = bd.Sketch() + strips
    grid = grid & clip
    tread = bd.extrude(bd.Pos(0, 0, MAT_THICKNESS - 0.01) * grid, amount=HATCH_HEIGHT + 0.01,
                       dir=(0, 0, 1))
    mat = base.fuse(tread).clean()
    if hole:
        mat = mat - stadium_cut(CABLE_HOLE[0] + 2 * MAT_CLEARANCE, CABLE_HOLE[1] + 2 * MAT_CLEARANCE,
                                *CABLE_XY, -1.0, 5.0)
    return one_solid(mat, "mat")


def liner_set():
    """Every compartment's mat, at its place in the frame's layout, on Z = 0."""
    mats = []
    for side in SIDES:
        x, y = CADDY_XY[side]
        for name, (xr, yr) in pockets(side).items():
            if name == "spine_slot":
                continue
            mat = mat_shape(side, xr, yr, hole=(name == "end_pocket"))
            mat = bd.Pos(x, handed_y(y), 0) * handed(mat)
            mats.append(finish(mat, f"mat_{side}_{name}", MAT_COLOR, fdm(tpu=True)))
    return mats


# ---------------------------------------------------------------- models
@model
def outer_dropin_frame():
    body = frame_shell() - frame_floor_cuts()
    body = one_solid(body, "outer frame")
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 0.01 and abs(bb.max.Z - TRAY_DEPTH) < 0.01, bb
    assert max(bb.size.X, bb.size.Y) < BED_SIZE, f"frame {bb.size} over the bed"
    return finish(handed(body), "outer_dropin_frame", FRAME_COLOR, fdm())


@model
def sub_caddy_left():
    """Front bay caddy: sunglasses bay | spine | accessory bay + end pocket (front wall 5 deg)."""
    return finish(handed(caddy_body("left")), "sub_caddy_left", CADDY_COLOR, fdm())


@model
def sub_caddy_right():
    """Rear bay caddy: two side bays flanking the spine, a full-width end pocket (rear wall 17 deg)."""
    return finish(handed(caddy_body("right")), "sub_caddy_right", CADDY_COLOR, fdm())


@model
def folding_handle():
    """Printed flat: the U lies on the bed, the pins horizontal with their flats on the bed."""
    body = bd.Pos(0, 0, AXIS_UP) * handle_axis_frame()
    return finish(body, "folding_handle", HANDLE_COLOR, fdm())


@model
def tpu_liners():
    return bd.Compound(children=liner_set(), label="tpu_liners")


@model
def fit_test_ring():
    """The top of the frame down past the strips: ledge rim, tab notches, strip relief, band,
    lip seat and latch notch."""
    z0 = FIT_RING_Z0
    ring = frame_shell(wire=False) & box_between((-BIG, BIG), (-BIG, BIG), (z0, Z_TOP + 1))
    ring = bd.Pos(0, 0, -z0) * one_solid(ring, "fit ring")
    return finish(handed(ring), "fit_test_ring", FRAME_COLOR, fdm())


def caddy_at(side):
    """The caddy's origin in the finished (handed) frame."""
    x, y = CADDY_XY[side]
    return x, handed_y(y)


def pivot_axis(side):
    """+angle lifts the handle from folded (over +X) toward upright."""
    x, y = caddy_at(side)
    return bd.Axis((x, y, Z_SEAT + Z_PIVOT), (0, -1, 0))


def placed_handle(side, angle):
    handle = bd.Pos(0, 0, -AXIS_UP) * folding_handle().shape
    x, y = caddy_at(side)
    return bd.Pos(x, y, Z_SEAT + Z_PIVOT) * bd.Rot(0, -angle, 0) * handle


def placed_parts(lift=0.0):
    frame = outer_dropin_frame().shape
    left = bd.Pos(*caddy_at("left"), Z_SEAT + lift) * sub_caddy_left().shape
    right = bd.Pos(*caddy_at("right"), Z_SEAT + lift) * sub_caddy_right().shape
    liners = bd.Pos(0, 0, Z_SEAT + FLOOR_THICKNESS + lift) * tpu_liners().shape
    finish(frame, "outer_dropin_frame", FRAME_COLOR)
    finish(left, "sub_caddy_left", CADDY_COLOR)
    finish(right, "sub_caddy_right", CADDY_COLOR)
    liners.label = "tpu_liners"
    return frame, left, right, liners


@model
def bento_assembly():
    """Seated in the frame; each handle on a revolute joint at HANDLE_OPEN_ANGLE_DEG.

    Poses: `folded` (0, lid closes) and `upright` (90, carry).
    """
    frame, left, right, liners = placed_parts()
    parts = [frame, left, right, liners]
    if FOLDING:
        for caddy, side in ((left, "left"), (right, "right")):
            handle = finish(placed_handle(side, 0.0), f"folding_handle_{side}", HANDLE_COLOR)
            hinge = bd.RevoluteJoint(f"hinge_{side}", caddy, axis=pivot_axis(side),
                                     angular_range=(0, 90))
            bd.RigidJoint(f"hinge_{side}", handle, hinge.location)
            hinge.connect_to(handle.joints[f"hinge_{side}"], angle=HANDLE_OPEN_ANGLE_DEG)
            parts.append(handle)
    asm = bd.Compound(children=parts, label="bento_assembly")
    bb = asm.bounding_box()
    if not FOLDING or HANDLE_OPEN_ANGLE_DEG == 0:
        assert abs(bb.size.Z - TRAY_DEPTH) < 0.01, bb.size
    if FOLDING:
        mechanism_state(asm, "folded", hinge_left=0, hinge_right=0)
        mechanism_state(asm, "upright", hinge_left=90, hinge_right=90)
    return asm


@model
def bento_exploded_view():
    """Both caddies (with their liners and handles) lifted out: their floors EXPLODE_GAP above the rim."""
    lift = Z_TOP + EXPLODE_GAP - Z_SEAT
    frame, left, right, liners = placed_parts(lift)
    parts = [frame, left, right, liners]
    if FOLDING:
        for side in SIDES:
            handle = bd.Pos(0, 0, lift) * placed_handle(side, HANDLE_OPEN_ANGLE_DEG)
            parts.append(finish(handle, f"folding_handle_{side}", HANDLE_COLOR))
    return bd.Compound(children=parts, label="bento_exploded_view")


if __name__ == "__main__":
    fit_test_ring()
    outer_dropin_frame()
    sub_caddy_left()
    sub_caddy_right()
    folding_handle()
    tpu_liners()
    bento_assembly()
    bento_exploded_view()
