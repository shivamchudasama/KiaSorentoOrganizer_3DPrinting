"""Concept 4 (after `docs/references/InternalTray.avif`): a two-layer organizer for the
centre-armrest bin of the Kia Sorento 2026, India spec (MQ4 facelift, RHD). This script holds
the lower layer so far.

The lower tray stands on the bin's felt floor, full length, well under the slotted strips;
the upper layer, a half-length tray along the rear half, would hang from the strips' tabs over
it, like the factory sliding tray (not modelled yet). The tray is a tub that follows the scanned
cavity (`src/reference_bin_cavity/`, `docs/measurements.md` sections 5 and 11) `fit_clearance`
inside it from the felt to its top (`bg.FittedTub`): its plan tapers like the bin's, wider toward
the front, and its walls lean as the bin's do at each height. Standing on the felt with nothing
else to locate it, it has to fill the bin all round; a rectangular drafted tub (as c1-c3), sized
to the bin's narrow rear end, stood 6-8 mm off each side wall at the front end. Its bottom edge
is chamfered (`bottom_chamfer` high, no wall
facing the plate at under 45 deg) to clear the floor fillet under the felt. `tray_height` (bin height of its top) leaves `TOP_TRAY_ROOM` under the strips' fins
(Z 176.5) for the upper tray; the upper tray's depth is not decided yet.

Layout, as in the photo (vertical dividers, `divider_drop` under the rim):
  - a full-length bay along one side wall (`long_bay_width`), the car's right as photographed
    (`long_bay_on_right` = 0 puts it on the left);
  - the rest split across at `front_bay_length` from the front wall: a rear bay, and in front
    of it two bays side by side, split lengthwise at `front_split`.
The photo's small round knob on top of the long divider is replaced by a folding carry handle,
the same snap-in U-handle as concept 3's caddies (`folding_handle`, printed flat). It stands
over the tray's centre of mass, so the tray lifts out level:
  - its pivot axis runs across the car over the cross divider, which `front_bay_length` puts
    under the centre of mass along X;
  - its legs' pins snap into two trunnion posts on that divider, one at its junction with the
    long divider (that post's outer face flush with the long divider's), which puts the handle
    within a few mm of the centre of mass across.
It turns through 180 deg: folded flat over the rear bay (0, `FOLDED_BELOW_RIM` under the rim),
upright (90, to lift the tray out), folded flat over the front bays (180, lower still: the
pivot is off-centre in the handle's thickness). Folded either way it is under the rim, so the
upper layer still fits over it. Under each leg the cross divider is notched past the leg tip's
sweep; under the folded grip the long divider and the front split are notched, and the
notches' floors are its rests at 0 and 180 deg.

Frame (mm, +Z up, tray floor on Z = 0, printed as modelled):
  -X  front of the car (console buttons)                 +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  X = Y = 0 on the bin's throat centre, as in the cavity model; the tray's underside is
  Z_BASE above the bin's felt floor.
Process: FDM, PETG.
Check: cad model dfm "$ID" --process printing --technology fdm --build-volume 256x256x256
"""

import functools
import math
import sys
from pathlib import Path

import build123d as bd
from cad import model
from cad.build123d import configuration_sequence, mechanism_state

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reference_bin_cavity"))
import bin_geometry as bg  # noqa: E402

# ---------------------------------------------------------------- parameters
TRAY_HEIGHT = model.param("tray_height", 120.0, min=40, max=170, unit="mm")
Z_BASE = model.param("z_base", 0.0, min=0, max=5, unit="mm")      # underside over the felt's mean
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0.5, max=4, unit="mm")
WALL_THICKNESS = model.param("wall_thickness", 2.0, min=1.2, max=4, unit="mm")
FLOOR_THICKNESS = model.param("floor_thickness", 2.0, min=1.2, max=5, unit="mm")
OUTER_CORNER_RADIUS = model.param("outer_corner_radius", 8.0, min=4, max=20, unit="mm")
BOTTOM_CHAMFER = model.param("bottom_chamfer", 3.0, min=1, max=8, unit="mm")   # its height
BED_SIZE = model.param("bed_size", 256.0, min=200, max=400, unit="mm")

# Layout
LONG_BAY_ON_RIGHT = model.param("long_bay_on_right", 1, min=0, max=1)
LONG_BAY_WIDTH = model.param("long_bay_width", 60.0, min=30, max=100, unit="mm")
FRONT_BAY_LENGTH = model.param("front_bay_length", 86.0, min=40, max=140, unit="mm")  # cross divider (and handle) under the centre of mass
FRONT_SPLIT = model.param("front_split", 0.5, min=0.2, max=0.8)
DIVIDER_THICKNESS = model.param("divider_thickness", 2.0, min=1.2, max=4, unit="mm")
DIVIDER_DROP = model.param("divider_drop", 2.0, min=0.5, max=10, unit="mm")
INTERNAL_FILLET = model.param("internal_fillet", 3.0, min=1, max=5, unit="mm")
HANDLE_OPEN_ANGLE_DEG = model.param("handle_open_angle", 0.0, min=0, max=180, unit="deg")  # 0 folded rearward

# Folding handle: concept 3's (`sorento_bento_caddy_organizer.py`), drawn about its pivot axis
# (along Y, over the cross divider), upright along +Z
HANDLE_WIDTH = 72.0                         # outside the legs, along the divider
HANDLE_HEIGHT = 34.0                        # pivot axis to the top of the grip
HANDLE_T = 6.0                              # section in the handle's plane (flexes to snap in)
HANDLE_D = 8.0                              # section across it (printed thickness)
HANDLE_TIP = 4.0                            # leg past the pivot axis
HANDLE_ARCH_R = (9.0, 4.0)                  # outer, inner corner radii of the U
HANDLE_FILLET, HANDLE_BED_CHAMFER = 2.5, 1.2
PIN_D, PIN_L, PIN_RADIAL_CLEAR, PIN_CHAMFER = 4.0, 3.0, 0.2, 0.6
AXIAL_PLAY = 0.4                            # each leg to its trunnion post
BORE_EXTRA = 0.5                            # bore deeper than the pin
POST_T = 5.0                                # trunnion post, along the divider
POST_HALF = 7.0                             # trunnion post, across the divider (a 14 mm post, as c3's spine)
POST_ABOVE_BORE = 2.8
POST_UNDER_BORE = 3.0
FOLDED_BELOW_RIM = 3.0
REST_GAP = 0.2                              # folded grip above the floors of its notches
SWEEP_CLEAR = 1.0                           # divider notches past the handle's sweep
SNAP_CLEAR = 1.5                            # leg notches past a leg spread to snap its pin in
STEEP = 1.05                                # post undersides: drop per mm across (just over 45 deg)
HANDLE_COLOR = "#4B5563"

RIM_FILLET = 0.8
TRAY_COLOR = "#2B2D30"
BIG = 400.0

# ---------------------------------------------------------------- derived numbers
Z_TOP = Z_BASE + TRAY_HEIGHT                         # bin height of the tray's top
TOP_TRAY_ROOM = bg.STRIP_FIN_Z - Z_TOP               # under the strips, for the upper tray
assert Z_TOP < bg.STRIP_FIN_Z - 10, f"the tray's top ({Z_TOP}) is within 10 mm of the strips"
# the tub: the bin's cavity fit_clearance in, from its underside to its top (tray heights)
TUB = bg.FittedTub(Z_BASE, Z_TOP, FIT_CLEARANCE, OUTER_CORNER_RADIUS)
Z_DIV = TRAY_HEIGHT - DIVIDER_DROP                   # divider tops
SIDE = 1.0 if LONG_BAY_ON_RIGHT else -1.0            # the long bay's side


def inner_walls(z):
    """(x_front, x_rear, left(x), right(x)) of the tray's inside at height z."""
    return TUB.walls(z, WALL_THICKNESS)


def cavity(z0, z1):
    """The tray's inside between heights z0 and z1, cut from one loft over its whole height: the
    tub's walls are several loft bands, and two lofts ending at different heights do not share
    their faces exactly (the bays' pockets and the cut over the dividers overlap 1 mm), which
    leaves the cuts in inside-out pieces."""
    return inner_solid() & box_between((-BIG, BIG), (-BIG, BIG), (z0, z1))


@functools.cache
def inner_solid():
    return TUB.loft(FLOOR_THICKNESS, TRAY_HEIGHT + 2, WALL_THICKNESS)


# Layout at floor level (the dividers stand vertical; the walls lean out above them). The side
# walls splay out toward the front, so the bays along them widen forward: widths are taken
# across the cross divider's X
T2 = DIVIDER_THICKNESS / 2
X_FRONT_IN, X_REAR_IN, LEFT_IN, RIGHT_IN = inner_walls(FLOOR_THICKNESS)
X_DIV2 = X_FRONT_IN + FRONT_BAY_LENGTH + T2                     # cross divider
Y_LEFT_IN, Y_RIGHT_IN = LEFT_IN(X_DIV2), RIGHT_IN(X_DIV2)
Y_LONG_WALL = Y_RIGHT_IN if SIDE > 0 else Y_LEFT_IN
Y_OTHER_WALL = Y_LEFT_IN if SIDE > 0 else Y_RIGHT_IN
Y_DIV1 = Y_LONG_WALL - SIDE * (LONG_BAY_WIDTH + T2)             # long divider
SPLIT_SPAN = abs(Y_OTHER_WALL - Y_DIV1) - T2                    # front bays' width together
Y_DIV3 = Y_DIV1 - SIDE * (T2 + FRONT_SPLIT * (SPLIT_SPAN - DIVIDER_THICKNESS) + T2)   # front split
assert X_REAR_IN - (X_DIV2 + T2) >= 30, "the rear bay is under 30 mm long at the floor"

# Handle (tray frame). u = x - X_DIV2: along the car from the cross divider's centre plane; the
# pivot axis runs along Y over the cross divider; 0 deg folds the handle toward +X (rear bay).
HANDLE_IN = HANDLE_WIDTH / 2 - HANDLE_T             # legs' inner faces at -+30 from HANDLE_Y
PIN_BORE = PIN_D + 2 * PIN_RADIAL_CLEAR             # 4.4
AXIS_UP = PIN_D / 2 * math.sin(math.radians(45))    # pivot axis above the handle's bed face: the
                                                    # pins' flat lies on the plate, the rest 45 deg up
Z_PIVOT = TRAY_HEIGHT - FOLDED_BELOW_RIM - (HANDLE_D - AXIS_UP)
POST_OUT = HANDLE_IN - AXIAL_PLAY                   # 29.6
POST_IN = POST_OUT - POST_T
POST_TOP = Z_PIVOT + PIN_BORE / 2 + POST_ABOVE_BORE
POST_LOW = Z_PIVOT - PIN_BORE / 2 - POST_UNDER_BORE  # where the post's 45 deg underside starts
# the long-bay post's outer face flush with the long divider's face in the long bay
HANDLE_Y = Y_DIV1 + SIDE * (T2 - POST_OUT)
# how far below the axis the leg tip's corners reach while the handle turns from 0 to 180 deg
TIP_SWEEP = max(-(x * math.sin(math.radians(a)) + z * math.cos(math.radians(a)))
                for a in range(181) for x, z in ((-HANDLE_TIP, -AXIS_UP), (-HANDLE_TIP, HANDLE_D - AXIS_UP)))
Z_NOTCH = Z_PIVOT - TIP_SWEEP - SWEEP_CLEAR         # the cross divider's top under each leg
U_SWEEP = math.hypot(HANDLE_TIP, HANDLE_D - AXIS_UP) + SWEEP_CLEAR   # the tip's reach along the car
# snapping in, each leg spreads outward by the pin's length at the pin, more at its tip
SNAP_SPREAD = PIN_L * (HANDLE_HEIGHT + HANDLE_TIP) / HANDLE_HEIGHT
Y_LEG_NOTCH = HANDLE_WIDTH / 2 + SNAP_SPREAD + SNAP_CLEAR        # leg notches' outer end, from HANDLE_Y
# the grip's sweep where it passes the divider tops, and where it lies folded
# (the grip's inside, less the U's inner corner radius: the corners reach in over the dividers)
U_GRIP_IN = math.sqrt((HANDLE_HEIGHT - HANDLE_T - HANDLE_ARCH_R[1]) ** 2 - (Z_DIV - Z_PIVOT) ** 2) - 0.5
U_GRIP_OUT = math.hypot(HANDLE_HEIGHT, HANDLE_D - AXIS_UP) + SWEEP_CLEAR
Z_REST = {1: Z_PIVOT - AXIS_UP - REST_GAP,                      # folded rearward: bed face down
          -1: Z_PIVOT - (HANDLE_D - AXIS_UP) - REST_GAP}        # folded forward: turned over, lower
assert POST_TOP < Z_DIV, "trunnion posts stand above the dividers"
# the dividers along the car must pass between the legs (under the grip, notched), not under one
for _y in (Y_DIV1, Y_DIV3):
    assert abs(_y - HANDLE_Y) + T2 <= HANDLE_IN - AXIAL_PLAY + 1e-6 or abs(_y - HANDLE_Y) - T2 >= HANDLE_WIDTH / 2 + 1, \
        f"a divider at y {_y:.1f} runs under a handle leg"


def toward_wall(y_from, sign):
    """A y range from y_from out past the wall on the `sign` side."""
    return tuple(sorted((y_from, sign * BIG)))


BAYS = {                     # each bay as an x range and a y range (open ends run into the walls)
    "long_bay": ((-BIG, BIG), toward_wall(Y_DIV1 + SIDE * T2, SIDE)),
    "rear_bay": ((X_DIV2 + T2, BIG), toward_wall(Y_DIV1 - SIDE * T2, -SIDE)),
    "front_inner_bay": ((-BIG, X_DIV2 - T2), tuple(sorted((Y_DIV1 - SIDE * T2, Y_DIV3 + SIDE * T2)))),
    "front_outer_bay": ((-BIG, X_DIV2 - T2), toward_wall(Y_DIV3 - SIDE * T2, -SIDE)),
}


# ---------------------------------------------------------------- helpers
def box_between(x, y, z):
    return bd.Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * bd.Box(
        x[1] - x[0], y[1] - y[0], z[1] - z[0])


def one_solid(shape, name):
    solids = shape.solids()
    assert len(solids) == 1, f"{name} is {len(solids)} solids"
    return solids[0]


def edge_faces(shape):
    """Map each edge to the faces that share it."""
    table = {}
    for f in shape.faces():
        for e in f.edges():
            table.setdefault(e, []).append(f)
    return table


def is_tangent(faces, edge):
    if len(faces) != 2:
        return False
    p = edge.center()
    return abs(faces[0].normal_at(p).dot(faces[1].normal_at(p))) > 0.999


def pocket(name):
    """The air of one bay from the floor to 1 mm over the divider tops, its floor and corners
    rounded (not its top edges)."""
    xr, yr = BAYS[name]
    air = one_solid(cavity(FLOOR_THICKNESS, Z_DIV + 1) & box_between(xr, yr, (FLOOR_THICKNESS - 1, Z_DIV + 2)),
                    name)
    rounds = [e for e, fs in edge_faces(air).items()
              if e.bounding_box().min.Z < Z_DIV and not is_tangent(fs, e)]
    return air.fillet(INTERNAL_FILLET, rounds)


def tray_body():
    """The tub, its bottom edge chamfered, with each bay and the space over the dividers cut out
    of it (cut rather than shell + dividers: that fuse fails on their shared faces); the rim
    rounded. The divider tops stay square: OCCT rounds only 4 of their 20 edges, at 0.8 or 0.5."""
    # the chamfer: the outline at the plate inset so that the steepest-leaning wall (the rear,
    # 16 deg) rises from it at just over 45 deg; the others rise steeper
    inset = BOTTOM_CHAMFER * (0.98 - TUB.max_lean(0.0, BOTTOM_CHAMFER))
    outer = bd.loft([TUB.section(0.0, inset)] + TUB.sections(BOTTOM_CHAMFER, TRAY_HEIGHT), ruled=True)
    body = outer - cavity(Z_DIV, TRAY_HEIGHT + 2) - [pocket(n) for n in BAYS]
    body = one_solid(body, "tray body")
    return bg.fillet_top(body, TRAY_HEIGHT, min(RIM_FILLET, 0.45 * WALL_THICKNESS))


# ---------------------------------------------------------------- handle mount
def y_cylinder(r, y0, y1, x, z):
    lo, hi = sorted((y0, y1))
    return bd.Pos(x, (lo + hi) / 2, z) * bd.Rot(90, 0, 0) * bd.Cylinder(r, hi - lo)


def u_box(ur, yr, zr):
    """A box given along the car from the cross divider (u) instead of in x."""
    return box_between((X_DIV2 + ur[0], X_DIV2 + ur[1]), yr, zr)


def u_prism(yr, pts):
    """A prism along Y over yr, its section given as (u, z) points."""
    face = bd.Face(bd.Wire.make_polygon([bd.Vector(X_DIV2 + u, yr[0], z) for u, z in pts], close=True))
    return bd.extrude(face, amount=yr[1] - yr[0], dir=(0, 1, 0))


def handle_span(r0, r1):
    """The y ranges r0..r1 out from the handle's centre, both sides."""
    return [tuple(sorted((HANDLE_Y + s * r0, HANDLE_Y + s * r1))) for s in (-1, 1)]


def handle_notches():
    """Under each leg, the cross divider down past the leg tip's sweep, and out past the leg
    spread to snap its pin into the post; under the folded grip, each way, the dividers along the
    car down to the grip's rest (their floors stop it)."""
    top = (None, TRAY_HEIGHT + 1)
    cuts = [u_box((-U_SWEEP, U_SWEEP), yr, (Z_NOTCH, top[1])) for yr in handle_span(POST_OUT + 0.2, Y_LEG_NOTCH)]
    grip_y = (HANDLE_Y - HANDLE_WIDTH / 2 - 1, HANDLE_Y + HANDLE_WIDTH / 2 + 1)
    for s in (1, -1):
        ur = tuple(sorted((s * U_GRIP_IN, s * U_GRIP_OUT)))
        cuts.append(u_box(ur, grip_y, (Z_REST[s], top[1])))
    return cuts


def trunnion_posts():
    """A post on the cross divider inside each leg, its pin bore along Y; its underside narrows
    to the divider at just over 45 deg (prints unsupported)."""
    h = POST_HALF
    z_low = POST_LOW - STEEP * (h - T2)
    pts = [(-h, POST_TOP), (h, POST_TOP), (h, POST_LOW), (T2 - 0.01, z_low),
           (-T2 + 0.01, z_low), (-h, POST_LOW)]
    return [bg.fillet_top(u_prism(yr, pts), POST_TOP, 2.0) for yr in handle_span(POST_IN, POST_OUT)]


def pin_bores():
    depth = PIN_L + BORE_EXTRA
    return [y_cylinder(PIN_BORE / 2, HANDLE_Y + s * (POST_OUT + 1), HANDLE_Y + s * (POST_OUT - depth),
                       X_DIV2, Z_PIVOT) for s in (-1, 1)]


def tray_with_mount():
    body = tray_body() - handle_notches()
    body = one_solid(body, "notched tray").fuse(*trunnion_posts()).clean()
    return one_solid(body - pin_bores(), "lower tray")


# ---------------------------------------------------------------- folding handle
def u_face():
    """The handle's outline in its own plane (XY): pivot axis on the Y axis, grip toward +X."""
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
    body = bg.fillet_top(body, d - AXIS_UP, HANDLE_FILLET)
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


def pivot_axis():
    """+angle lifts the handle from folded rearward (over +X) through upright to folded forward."""
    return bd.Axis((X_DIV2, HANDLE_Y, Z_PIVOT), (0, -1, 0))


def placed_handle(angle):
    """The handle on its pivot, `angle` up from folded rearward."""
    handle = bd.Pos(0, 0, -AXIS_UP) * folding_handle().shape     # its axis on the origin, legs along +X
    return bd.Pos(X_DIV2, HANDLE_Y, Z_PIVOT) * bd.Rot(0, -angle, 0) * handle


# ---------------------------------------------------------------- models
@model
def folding_handle():
    """Printed flat: the U lies on the bed, the pins horizontal with their flats on the bed.
    The same part as concept 3's."""
    body = bd.Pos(0, 0, AXIS_UP) * handle_axis_frame()
    from bd_materials import plastics
    from bd_materials.processes import fdm
    body.material = plastics.petg(process=fdm(layer_height_mm=0.2))
    body.color, body.label = HANDLE_COLOR, "folding_handle"
    return body


@model
def lower_tray():
    body = tray_with_mount()
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 0.01 and abs(bb.max.Z - TRAY_HEIGHT) < 0.01, f"tray bounds {bb}"
    assert max(bb.size.X, bb.size.Y) < BED_SIZE - 1, f"tray {bb.size} over the bed"
    print(f"lower_tray: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, top at bin Z "
          f"{Z_TOP:.1f}, {TOP_TRAY_ROOM:.1f} mm under the strips' fins for the upper tray")
    for name, (xr, yr) in BAYS.items():
        x0, x1 = max(xr[0], X_FRONT_IN), min(xr[1], X_REAR_IN)
        widths = [min(yr[1], RIGHT_IN(x)) - max(yr[0], LEFT_IN(x)) for x in (x1, x0)]
        print(f"  {name}: {x1 - x0:.0f} long x {widths[0]:.0f}-{widths[1]:.0f} wide (rear-front end) at the floor")
    cm = body.center(bd.CenterOf.MASS)
    print(f"  handle: pivot at X {X_DIV2:.1f}, Y {HANDLE_Y:.1f}, Z {Z_PIVOT:.1f}; the tray's centre of mass "
          f"at X {cm.X:.1f}, Y {cm.Y:.1f}, Z {cm.Z:.1f} (off by {X_DIV2 - cm.X:+.1f}, {HANDLE_Y - cm.Y:+.1f})")

    from bd_materials import plastics
    from bd_materials.processes import fdm
    body.material = plastics.petg(process=fdm(layer_height_mm=0.2))
    body.color = TRAY_COLOR
    body.label = "lower_tray"
    return body


def handled_parts(angle):
    """The lower tray and its handle on a revolute joint at `angle` (0 folded rearward, 90
    upright, 180 folded forward)."""
    tray = lower_tray().shape
    tray.label, tray.color = "lower_tray", TRAY_COLOR
    handle = placed_handle(0.0)
    handle.label, handle.color = "folding_handle", HANDLE_COLOR
    hinge = bd.RevoluteJoint("handle_hinge", tray, axis=pivot_axis(), angular_range=(0, 180))
    bd.RigidJoint("handle_hinge", handle, hinge.location)
    hinge.connect_to(handle.joints["handle_hinge"], angle=angle)
    return tray, handle


@model
def lower_tray_with_handle():
    """The lower tray with its folding handle, at `handle_open_angle` (0: folded rearward).
    Poses: `folded_rear` (0), `upright` (90, to lift the tray out), `folded_front` (180); the
    sequence `fold` (in the GLB) swings it through all three."""
    asm = bd.Compound(children=list(handled_parts(HANDLE_OPEN_ANGLE_DEG)), label="lower_tray_with_handle")
    mechanism_state(asm, "folded_rear", handle_hinge=0)
    mechanism_state(asm, "upright", handle_hinge=90)
    mechanism_state(asm, "folded_front", handle_hinge=180)
    configuration_sequence(asm, "fold", [(0, "folded_rear"), (1.5, "upright"), (3, "folded_front"),
                                         (4, "folded_front"), (5.5, "upright"), (7, "folded_rear"),
                                         (8, "folded_rear")])
    return asm


@model
def two_layer_assembly():
    """The organizer as it stands in the bin, tray floor on Z = 0: the lower tray (handle
    folded rearward) so far."""
    asm = bd.Compound(children=list(handled_parts(0.0)), label="two_layer_assembly")
    bb = asm.bounding_box()
    assert abs(bb.max.Z - TRAY_HEIGHT) < 0.01, f"the folded handle stands over the rim: {bb.max.Z:.2f}"
    return asm


if __name__ == "__main__":
    lower_tray()
    folding_handle()
    lower_tray_with_handle()
    two_layer_assembly()
