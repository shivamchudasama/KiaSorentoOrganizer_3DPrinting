"""Removable dual-handle bento caddy organizer, Kia Sorento 2026 India spec (MQ4, RHD).

Concept 3 (`docs/references/Concept_Design_3.png`): an outer frame hangs from its flange in
the armrest bin and holds two drafted bays side by side along the car. A removable bento
sub-caddy drops into each bay and rests on a 45 deg lip seat, its lip flush with the frame
rim. Each caddy carries a snap-in U-handle on a central spine; the handle folds flat below
the rim so the lid closes, or stands upright to lift the caddy out.

Frame (mm, +Z up; each printed part modelled as it prints, lowest floor on Z = 0):
  -X  front of the car (latch notch)        +X  rear of the car
  +Y  the car's right = driver's side in an RHD car
`mirror_for_rhd` = 0 mirrors every part across the car's centre line for LHD.

Fits (CADDY_CLEARANCE = c): every caddy surface has a frame surface c away from it. Walls
and floor are c apart, and the frame's lip seat lies along the caddy's 45 deg lip underside.
So a caddy rests on its lip with its floor c clear of the frame floor and its lip top
flush with the rim.

Z stack in the assemblies:
  0 ......... 2.5   frame floor
  3.0 ....... 65.0  caddy (floor down; lip top flush with the frame rim)
  55.4              handle pivot axis; a folded handle spans 54 - 62, 3 below the rim

The outer numbers come from an aftermarket MQ4 tray listing, not from the car: print
`fit_test_ring` first and tune the params.

Process: FDM. Frame, caddies and handles in PETG/ABS, liners in TPU 95A, each printed as modelled.
Check: cad model dfm "$ID" --process printing --technology fdm
"""

import math

import build123d as bd
from cad import model
from cad.build123d import mechanism_state

# ---------------------------------------------------------------- parameters
FLANGE_LENGTH = model.param("flange_length", 288.0, min=200, max=340, unit="mm")
FLANGE_WIDTH = model.param("flange_width", 211.0, min=150, max=260, unit="mm")
TRAY_DEPTH = model.param("tray_depth", 65.0, min=45, max=110, unit="mm")
FLANGE_OVERHANG = model.param("flange_overhang", 7.5, min=3, max=15, unit="mm")
WALL_THICKNESS = model.param("wall_thickness", 2.5, min=1.6, max=4, unit="mm")
FLOOR_THICKNESS = model.param("floor_thickness", 2.5, min=1.6, max=5, unit="mm")
CADDY_CLEARANCE = model.param("caddy_clearance", 0.5, min=0.2, max=1.5, unit="mm")
DRAFT_ANGLE_DEG = model.param("draft_angle", 3.5, min=0, max=8, unit="deg")
CORNER_RADIUS = model.param("corner_radius", 13.0, min=8, max=25, unit="mm")
SADDLE_THICKNESS = model.param("saddle_thickness", 5.0, min=4.5, max=12, unit="mm")
FOLDING_HANDLE = model.param("folding_handle", 1, min=0, max=1)    # 1 = snap-in folding U-handle, 0 = fixed arch
HANDLE_OPEN_ANGLE_DEG = model.param("handle_open_angle", 90.0, min=0, max=90, unit="deg")
MIRROR_FOR_RHD = model.param("mirror_for_rhd", 1, min=0, max=1)    # 1 = RHD, 0 = LHD
MAT_THICKNESS = model.param("mat_thickness", 1.6, min=1.0, max=3.0, unit="mm")
MAT_CLEARANCE = model.param("mat_clearance", 0.4, min=0.2, max=1.5, unit="mm")
FIT_RING_HEIGHT = model.param("fit_ring_height", 4.0, min=2, max=20, unit="mm")

# Features (fixed by the brief; edit here if needed)
FLANGE_THICKNESS = 3.0
RIM_FILLET = 1.0
LIP_WIDTH, LIP_THICKNESS = 2.5, 1.8         # caddy resting lip; its underside is a 45 deg chamfer
LATCH_NOTCH = (36.0, 10.0, 3.5)             # width, depth, bottom corner radius (frame front)
LATCH_REACH = 6.0                           # notch reaches this far inside the frame wall
THUMB_NOTCH = (28.0, 6.0)                   # chord, depth: caddy rim, -Y end
WIRE_CHANNEL = (14.0, 14.0)                 # width, depth: caddy rim, +Y end, over the end pocket
CABLE_HOLE = (22.0, 10.0)                   # oval in the end pocket floor
CABLE_XY = (-33.0, 64.0)                    # caddy frame: wire channel x, cable hole centre
FRAME_CABLE_SLOT = (30.0, 16.0)             # frame floor, under each caddy's cable hole
LIGHTEN_SLOT = (80.0, 30.0)                 # frame floor ovals, two per bay
LIGHTEN_XY = (30.0, -25.0)                  # +-x from the bay centre, y
INTERNAL_FILLET = 2.5                       # caddy floor-to-wall and divider corners
SPINE_SLOT = 9.0                            # slot between the spine's two walls
END_POCKET = {"left": 55.0, "right": 48.0}  # end pocket length, at mid depth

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

# ---------------------------------------------------------------- derived numbers
RHD = bool(MIRROR_FOR_RHD)
FOLDING = bool(FOLDING_HANDLE)
TAN = math.tan(math.radians(DRAFT_ANGLE_DEG))
Z_TOP = TRAY_DEPTH                                  # frame rim = caddy lip top
Z_FLANGE = Z_TOP - FLANGE_THICKNESS
TUB_L = FLANGE_LENGTH - 2 * FLANGE_OVERHANG         # 273: frame tub outside, at the rim
TUB_W = FLANGE_WIDTH - 2 * FLANGE_OVERHANG          # 196
BAY_L = (TUB_L - 2 * WALL_THICKNESS - SADDLE_THICKNESS) / 2     # 131.5 at the rim
BAY_W = TUB_W - 2 * WALL_THICKNESS                  # 191
BAY_X = (SADDLE_THICKNESS + BAY_L) / 2              # bay centres at -+BAY_X
BAY_R = CORNER_RADIUS - WALL_THICKNESS              # 10.5

CC = CADDY_CLEARANCE
CADDY_L, CADDY_W, CADDY_R = BAY_L - 2 * CC, BAY_W - 2 * CC, BAY_R - CC   # 130.5 x 190, R10
Z_SEAT = FLOOR_THICKNESS + CC                       # caddy underside in the frame
HC = Z_TOP - Z_SEAT                                 # caddy height, 62
LIP_Z = HC - LIP_THICKNESS                          # lip's outer edge, bottom
Z_CHAMF = (LIP_Z - LIP_WIDTH - HC * TAN) / (1 - TAN)    # where the 45 deg lip underside meets the wall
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


def caddy_inner_half(z):
    """Half length and half width of the caddy's cavity at height z (caddy frame)."""
    d = (z - HC) * TAN - WALL_THICKNESS
    return CADDY_L / 2 + d, CADDY_W / 2 + d


Z_MID = (FLOOR_THICKNESS + Z_DIV) / 2


def divider_y(pocket_length):
    """Centre of the cross divider that leaves an end pocket this long (at mid depth) at +Y."""
    return caddy_inner_half(Z_MID)[1] - pocket_length - WALL_THICKNESS / 2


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
    """Round every edge of the faces lying at height z."""
    faces = [f for f in shape.faces().filter_by(bd.Axis.Z) if abs(f.center().Z - z) < 1e-4]
    edges = list(dict.fromkeys(e for f in faces for e in f.edges()))
    return shape.fillet(radius, edges)


# ---------------------------------------------------------------- caddy envelope (shared by the fit)
def tub(z, grow=0.0):
    d = (z - HC) * TAN + grow
    return rrect(CADDY_L + 2 * d, CADDY_W + 2 * d, CADDY_R + d, z)


def lip(z, grow=0.0):
    d = LIP_WIDTH + grow
    return rrect(CADDY_L + 2 * d, CADDY_W + 2 * d, CADDY_R + d, z)


def caddy_envelope(grow=0.0, top=None):
    """A caddy's outside: drafted tub, 45 deg lip underside, lip; caddy frame.

    With grow = CADDY_CLEARANCE it is the air of a frame bay: every wall moved out by the
    clearance and the lip seat moved up by it too, which slides the 45 deg seat along the
    caddy's lip underside, so the caddy rests there with its floor the clearance up.
    """
    top = HC if top is None else top
    lift = grow
    return bd.loft([tub(-lift, grow), tub(Z_CHAMF + lift, grow), lip(LIP_Z + lift, grow),
                    lip(top, grow)], ruled=True)


# ---------------------------------------------------------------- outer frame (Part A)
def frame_outer():
    """Drafted tub, 45 deg flange underside, flange."""
    def tub_out(z):
        d = (z - Z_TOP) * TAN
        return rrect(TUB_L + 2 * d, TUB_W + 2 * d, CORNER_RADIUS + d, z)
    z_c = (Z_FLANGE - FLANGE_OVERHANG - Z_TOP * TAN) / (1 - TAN)
    flange = rrect(FLANGE_LENGTH, FLANGE_WIDTH, CORNER_RADIUS + FLANGE_OVERHANG, Z_FLANGE)
    return bd.loft([tub_out(0.0), tub_out(z_c), flange, bd.Pos(0, 0, FLANGE_THICKNESS) * flange],
                   ruled=True)


def bay_air():
    one = caddy_envelope(grow=CC, top=HC + 5)
    return [bd.Pos(sx * BAY_X, 0, Z_SEAT) * one for sx in (-1, 1)]


def latch_notch_frame():
    w, depth, r = LATCH_NOTCH
    x1 = -(TUB_L / 2 - WALL_THICKNESS) + LATCH_REACH
    tool = box_between((-FLANGE_LENGTH / 2 - 5, x1), (-w / 2, w / 2), (Z_TOP - depth, Z_TOP + 5))
    return tool.fillet(r, tool.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0])


def wire_notches_frame():
    """A U notch through the frame's +Y rim behind each caddy's wire channel."""
    w, depth = WIRE_CHANNEL
    y = (BAY_W / 2 - 1, FLANGE_WIDTH / 2 + 5)
    return [u_notch(w + 2 * CC, depth, Z_TOP, sx * BAY_X + CABLE_XY[0], y) for sx in (-1, 1)]


def saddle_relief():
    """Clears the saddle top between the two lip recesses down to the seat top, so no thin
    cusp is left standing between the recesses' rounded corners."""
    reach = SADDLE_THICKNESS / 2 - LIP_WIDTH + CADDY_R + LIP_WIDTH + CC
    half_w = CADDY_W / 2 + LIP_WIDTH + CC
    return box_between((-reach, reach), (-half_w, half_w), (Z_SEAT + LIP_Z + CC, Z_TOP + 1))


def frame_shell(wire=True):
    air = bay_air()
    body = frame_outer() - (air[0] + air[1]) - saddle_relief() - latch_notch_frame()
    if wire:
        body = body - wire_notches_frame()
    return fillet_top(one_solid(body, "frame shell"), Z_TOP, RIM_FILLET)


def frame_floor_cuts():
    z = (-1.0, FLOOR_THICKNESS + 1)
    cuts = []
    for sx in (-1, 1):
        xc = sx * BAY_X
        for dx in (-LIGHTEN_XY[0], LIGHTEN_XY[0]):
            cuts.append(stadium_cut(*LIGHTEN_SLOT, xc + dx, LIGHTEN_XY[1], *z, along_y=True))
        cuts.append(stadium_cut(*FRAME_CABLE_SLOT, xc + CABLE_XY[0], CABLE_XY[1], *z))
    return cuts


# ---------------------------------------------------------------- caddies (Parts B, C)
def cavity(z0, z1):
    return bd.loft([tub(z0, -WALL_THICKNESS), tub(z1, -WALL_THICKNESS)], ruled=True)


def mid_wall(z0, z1):
    """The caddy outline through the middle of its wall: clips what is fused to the wall."""
    return bd.loft([tub(z0, -WALL_THICKNESS / 2), tub(z1, -WALL_THICKNESS / 2)], ruled=True)


def pockets(side):
    """Each compartment as an (x range, y range) in the caddy frame, RHD as drawn.

    The handle folds toward +X, over the full-length bay on that side.
    """
    s, t = SPINE_SLOT / 2, WALL_THICKNESS / 2
    yd = divider_y(END_POCKET[side])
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


def pocket_air(xr, yr):
    """One compartment's air from the floor to above the divider tops, its floor edges and
    inside corners rounded (INTERNAL_FILLET)."""
    air = one_solid(cavity(FLOOR_THICKNESS, Z_DIV + 1)
                    & box_between(xr, yr, (FLOOR_THICKNESS - 1, Z_DIV + 2)), "pocket")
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


def caddy_cuts():
    """Rim notches and the cable hole, caddy frame, RHD as drawn."""
    cuts = []
    out = CADDY_W / 2 + LIP_WIDTH + 5
    inside = CADDY_W / 2 - WALL_THICKNESS - 1
    # lid-latch relief at both long ends (the caddy turns either way), flush with the frame notch
    w, depth, r = LATCH_NOTCH
    xs = (CADDY_L / 2 - WALL_THICKNESS - 1, CADDY_L / 2 + LIP_WIDTH + 5)
    tool = box_between(xs, (-w / 2 - CC, w / 2 + CC), (HC - depth, HC + 5))
    tool = tool.fillet(r + CC, tool.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0])
    cuts += [tool, bd.mirror(tool, bd.Plane.YZ)]
    # thumb notch: a shallow circular dip in the -Y end rim
    chord, sag = THUMB_NOTCH
    rt = ((chord / 2) ** 2 + sag ** 2) / (2 * sag)
    cuts.append(y_cylinder(rt, -out, -inside, 0.0, HC - sag + rt))
    # wire channel in the +Y end rim over the end pocket, and the cable hole in its floor
    cuts.append(u_notch(WIRE_CHANNEL[0], WIRE_CHANNEL[1], HC, CABLE_XY[0], (inside, out)))
    cuts.append(stadium_cut(*CABLE_HOLE, *CABLE_XY, -1.0, FLOOR_THICKNESS + 1))
    return cuts


def caddy_body(side):
    body = caddy_envelope() - cavity(Z_DIV, HC + 5)
    body = body - [pocket_air(*xy) for xy in pockets(side).values()]
    body = one_solid(body, "caddy shell")
    if FOLDING:
        body = body.fuse(*trunnion_posts(), *rest_pads()).clean()
    else:
        body = body.fuse(fixed_arch() & mid_wall(0, HC)).clean()
    body = body - caddy_cuts()
    if FOLDING:
        body = body - pin_bores()
    body = fillet_top(one_solid(body, f"sub caddy {side}"), HC, RIM_FILLET)
    size = body.bounding_box().size
    assert abs(size.X - (CADDY_L + 2 * LIP_WIDTH)) < 0.01 and abs(size.Z - HC) < 0.01, size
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


def pocket_floor(xr, yr):
    """A compartment's floor outline (unrounded), moved down to Z = 0."""
    region = bd.Pos(0, 0, -FLOOR_THICKNESS) * tub(FLOOR_THICKNESS, -WALL_THICKNESS)
    rect = bd.Pos((xr[0] + xr[1]) / 2, (yr[0] + yr[1]) / 2) * bd.Rectangle(xr[1] - xr[0], yr[1] - yr[0]).face()
    return (region & rect).faces()[0]


def mat_shape(xr, yr, hole):
    """A TPU mat on Z = 0: 45 deg edge clear of the R2.5 floor fillet, raised diagonal hatch."""
    floor = pocket_floor(xr, yr)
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
    for side, sx in (("left", -1), ("right", 1)):
        for name, (xr, yr) in pockets(side).items():
            if name == "spine_slot":
                continue
            mat = mat_shape(xr, yr, hole=(name == "end_pocket"))
            mat = bd.Pos(sx * BAY_X, 0, 0) * handed(mat)
            mats.append(finish(mat, f"mat_{side}_{name}", MAT_COLOR, fdm(tpu=True)))
    return mats


# ---------------------------------------------------------------- models
@model
def outer_dropin_frame():
    body = frame_shell() - frame_floor_cuts()
    body = one_solid(body, "outer frame")
    size = body.bounding_box().size
    assert abs(size.X - FLANGE_LENGTH) < 0.01 and abs(size.Y - FLANGE_WIDTH) < 0.01 \
        and abs(size.Z - TRAY_DEPTH) < 0.01, size
    return finish(handed(body), "outer_dropin_frame", FRAME_COLOR, fdm())


@model
def sub_caddy_left():
    """Front bay caddy: sunglasses bay | spine | accessory bay + end pocket."""
    return finish(handed(caddy_body("left")), "sub_caddy_left", CADDY_COLOR, fdm())


@model
def sub_caddy_right():
    """Rear bay caddy: two side bays flanking the spine, a full-width end pocket."""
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
    """The top FIT_RING_HEIGHT of the frame: flange, lip seat, upper walls and latch notch."""
    z0 = Z_TOP - FIT_RING_HEIGHT
    ring = frame_shell(wire=False) & box_between((-BIG, BIG), (-BIG, BIG), (z0, Z_TOP + 1))
    ring = bd.Pos(0, 0, -z0) * one_solid(ring, "fit ring")
    return finish(handed(ring), "fit_test_ring", FRAME_COLOR, fdm())


def pivot_axis(xc):
    """+angle lifts the handle from folded (over +X) toward upright."""
    return bd.Axis((xc, 0, Z_SEAT + Z_PIVOT), (0, -1, 0))


def placed_handle(xc, angle):
    handle = bd.Pos(0, 0, -AXIS_UP) * folding_handle().shape
    return bd.Pos(xc, 0, Z_SEAT + Z_PIVOT) * bd.Rot(0, -angle, 0) * handle


def placed_parts(lift=0.0):
    frame = outer_dropin_frame().shape
    left = bd.Pos(-BAY_X, 0, Z_SEAT + lift) * sub_caddy_left().shape
    right = bd.Pos(BAY_X, 0, Z_SEAT + lift) * sub_caddy_right().shape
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
        for caddy, side, sx in ((left, "left", -1), (right, "right", 1)):
            handle = finish(placed_handle(sx * BAY_X, 0.0), f"folding_handle_{side}", HANDLE_COLOR)
            hinge = bd.RevoluteJoint(f"hinge_{side}", caddy, axis=pivot_axis(sx * BAY_X),
                                     angular_range=(0, 90))
            bd.RigidJoint(f"hinge_{side}", handle, hinge.location)
            hinge.connect_to(handle.joints[f"hinge_{side}"], angle=HANDLE_OPEN_ANGLE_DEG)
            parts.append(handle)
    asm = bd.Compound(children=parts, label="bento_assembly")
    bb = asm.bounding_box()
    assert abs(bb.size.X - FLANGE_LENGTH) < 0.01 and abs(bb.size.Y - FLANGE_WIDTH) < 0.01, bb.size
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
        for side, sx in (("left", -1), ("right", 1)):
            handle = bd.Pos(0, 0, lift) * placed_handle(sx * BAY_X, HANDLE_OPEN_ANGLE_DEG)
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
