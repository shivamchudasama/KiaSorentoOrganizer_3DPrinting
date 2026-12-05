"""Cantilever swing-out tiered centre-console organizer, Kia Sorento 2026 India spec (MQ4, RHD).

Concept 2 (`docs/references/Concept_Design_2.png`, brief in `design_brief.md`): a drafted
lower tub that rests in the bin, and an upper tray above it that swings 45 deg about one
corner on an M5 pivot (heat-set insert in a boss of the lower tub, flanged printed bushing in
the upper tray's corner lug).

Sized to the scanned bin (`src/reference_bin_cavity/`, `docs/measurements.md` sections 9 and
11). The lower tub's walls lean like the bin's (front 5 deg, rear 17 deg, sides 2 deg) and it
is fitted `fit_clearance` inside the scanned cavity from its floor up to the throat; above the
throat a band flares out at 45 deg to the cavity (less the clearance), carried straight up
from where the walls start to curl over. Along the rear half both side walls step in, leaning
like the tub, to pass the slotted strips going down. The rim rests on the ledges under the
bin's top, like the factory tray: on the wall step along the front wall and the front half of
the side walls, and on the strips' shelf along the rear half, out to the walls above them less
`ledge_gap`. Each strip's four tabs stand in notches in the rim, and the rim behind each notch
hangs in the tab's slot as a hook, which locates the tub. Its top stands `top_above_rim` above the top of the section table (192.5), so that the upper
tray swings `swing_clearance` over the rim crest, which rises to 197.8 along the rear half of
the side walls (asserted; the deck beyond the crest is assumed no higher). The upper tray's
outline is the lower tub's outline at its top, before the strip relief: it sits above the
strips' tabs (194.15) and never passes them.

Frame (mm, +Z up, lower tub floor on Z = 0):
  -X  front of the car (latch notch)        +X  rear of the car (lid hinge)
  +Y  the car's right = driver's side in an RHD car
  X = Y = 0 on the bin's throat centre, as in the cavity model; the lower tub's underside is
  Z_BASE above the bin's felt floor.
The pivot sits in the rear corner on the passenger side (+X, -Y in RHD); the tray's front end
swings toward the passenger, opening the driver-side front of the lower tub. `mirror_for_rhd`
= 0 mirrors every part across the car's centre line for LHD (fitted to the same bin).

Z stack (closed):
  0 ......... 46.5  lower tub (Z_RIM = LOWER_TRAY_HEIGHT - gap), its top 5 above RIM_Z
  46.5 ...... 48.0  bushing thrust flange: the axial gap the upper tray swings in
  48.0 ...... 72.0  upper tray (UPPER_TRAY_HEIGHT): needs ~29 mm under the closed lid,
                    which is not measured

Print `fit_test_ring` (the lower tub's top down past the strips) first: it should drop onto
the ledges with the tabs in its notches, level, its top `top_above_rim` above the section
table's top (192.5), i.e. at 197.5.
Process: FDM. Trays in PETG/ASA/ABS, bushing in nylon/POM/PETG, each printed as modelled.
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
TOTAL_HEIGHT = model.param("total_height", 72.0, min=40, max=120, unit="mm")
LOWER_TRAY_HEIGHT = model.param("lower_tray_height", 48.0, min=25, max=90, unit="mm")
UPPER_TRAY_HEIGHT = model.param("upper_tray_height", 24.0, min=15, max=40, unit="mm")
TOP_ABOVE_RIM = model.param("top_above_rim", 5.0, min=-5, max=10, unit="mm")
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0.5, max=4, unit="mm")
LEDGE_GAP = model.param("ledge_gap", 0.3, min=0.1, max=0.8, unit="mm")  # rim off the walls and tabs above the ledges
SWING_CLEARANCE = model.param("swing_clearance", 1.0, min=0, max=5, unit="mm")  # upper tray over the rim crest
BED_SIZE = model.param("bed_size", 256.0, min=200, max=400, unit="mm")   # the part is capped 1 mm under it
FRONT_DRAFT = model.param("front_draft", 5.0, min=0, max=10, unit="deg")
REAR_DRAFT = model.param("rear_draft", 17.0, min=0, max=25, unit="deg")
SIDE_DRAFT = model.param("side_draft", 2.0, min=0, max=6, unit="deg")
WALL_THICKNESS = model.param("wall_thickness", 2.5, min=1.6, max=4, unit="mm")
FLOOR_THICKNESS = model.param("floor_thickness", 2.6, min=1.6, max=5, unit="mm")
CORNER_RADIUS = model.param("corner_radius", 8.0, min=4, max=25, unit="mm")
MIRROR_FOR_RHD = model.param("mirror_for_rhd", 1, min=0, max=1)          # 1 = RHD, 0 = LHD
SWING_ANGLE_DEG = model.param("swing_angle", 45.0, min=0, max=45, unit="deg")
PIVOT_SCREW_DIA = model.param("pivot_screw_dia", 5.0, min=3, max=6, unit="mm")
HEATSET_INSERT_OD = model.param("heatset_insert_od", 7.0, min=4, max=8, unit="mm")
BUSHING_CLEARANCE = model.param("bushing_clearance", 0.3, min=0.1, max=0.6, unit="mm")

# Features (fixed by the brief; edit here if needed)
RING_FROM_Z = bg.THROAT_Z - 3.0     # fit_test_ring: from here (bin height, under the strips) up
AXIAL_GAP = 1.5                     # bushing thrust flange = gap between the trays
RIM_FILLET = 1.0
NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_RADIUS = 36.0, 10.0, 3.5

# pivot (Section A-A)
PIVOT_INSET = 12.0                  # pivot axis from the lower tub's inner walls, at the boss top
BOSS_OD = 22.0
SHOULDER_OD = 19.0                  # raised thrust shoulder = bushing flange OD
SHOULDER_HEIGHT = 1.5
HEATSET_DEPTH = 9.0
SCREW_RELIEF_DIA, SCREW_RELIEF_DEPTH = 5.5, 8.0
GUSSET_REACH, GUSSET_TOP, GUSSET_T = 18.0, 40.0, 2.5
STOP_ANGLE = 135.0                  # stop rib position on the boss, deg about the pivot (RHD)
STOP_WIDTH, STOP_ENGAGE = 3.0, 1.5  # rib width; how far it reaches into the upper tray
STOP_R = (9.8, 12.0)                # rib radial span above the shoulder (2.2 wall)
STOP_GROOVE_CLEAR = 0.2
STOP_GROOVE_DEPTH = 2.0
SWING_MAX = 45.0                    # the hard stops
LUG_OD = 28.0
LUG_BORE = 12.0
LUG_CBORE_D, LUG_CBORE_DEPTH = 16.0, 3.5
BUSHING_FLANGE_OD = 19.0
BUSHING_AXIAL_PLAY = 0.4

# M5 hardware (shown in the assemblies, not printed)
SCREW_HEAD_D, SCREW_HEAD_H, SCREW_LEN = 9.5, 2.75, 30.0   # ISO 7380 M5x30 button head

# lower layout
NARROW_BAY_WIDTH = 45.0             # passenger-side bay behind the partition
PARTITION_DROP = 4.0
POCKET_LEG = 70.0                   # angled corner pocket, legs along the walls
POCKET_WALL_HEIGHT = 20.0
POCKET_RIB_RADII = (22.0, 36.0)
POCKET_RIB_HEIGHT = 10.0
RIB_T = 2.2
FLOOR_RIB_HEIGHT, FLOOR_RIB_PITCH, FLOOR_RIB_WIDTH, FLOOR_RIB_MARGIN = 0.8, 4.0, 2.2, 2.5

# upper layout (x from the upper tray's front inner wall, y from its centre line)
COIN_IDS = (28.5, 26.0, 23.5)       # Rs 20, Rs 10, Rs 5 (and smaller) - largest by the pivot
COIN_DEPTH = 16.0
COIN_WEB = 3.0
COIN_COLUMN = 40.0                  # coin / card column width, along X from the rear wall
THUMB_R, THUMB_DEPTH = 5.0, 10.0
CARD_SLOT_W, CARD_SLOT_L, CARD_TILT = 3.2, 58.0, 15.0
CARD_STEP_TOPS = (14.0, 18.0, 22.0)  # front to rear
CARD_SLOT_FLOOR = 3.0
PEN_W, PEN_L = 16.0, 140.0
PEN_BLOCK_TOP = 16.0
PEN_BLOCK_FROM_FRONT = 60.0         # pen block's front end
RAIL_T, RAIL_HEIGHT = 2.2, 10.0
FRONT_BAY_DEPTH = 45.5              # cross rail: front bay | main pad
SPLIT_RAIL_DY = -45.0               # splits the front bay
CABLE_SLOT = (5.0, 36.0)
CABLE_SLOT_DYS = (-40.0, 20.0)
HANDLE_CUT = (14.0, 44.0, 4.0)      # along X, along Y, corner radius
HANDLE_BLOCK = (20.0, 54.0)
HANDLE_LIP = 2.0

LOWER_COLOR = "#2B2D30"
UPPER_COLOR = "#3A3D42"
BUSHING_COLOR = "#D97706"
SCREW_COLOR = "#A8ADB4"
INSERT_COLOR = "#B8862B"

BIG = 400.0

# ---------------------------------------------------------------- derived numbers
assert abs(LOWER_TRAY_HEIGHT + UPPER_TRAY_HEIGHT - TOTAL_HEIGHT) < 1e-6, \
    "total_height must equal lower_tray_height + upper_tray_height"
RHD = bool(MIRROR_FOR_RHD)
Z_RIM = LOWER_TRAY_HEIGHT - AXIAL_GAP               # lower tub top
Z_SWING = LOWER_TRAY_HEIGHT                         # upper tray underside
Z_BASE = bg.RIM_Z + TOP_ABOVE_RIM - Z_RIM           # bin height of the lower tub's underside
Z_CHAMFER = bg.THROAT_Z - Z_BASE                    # tub top at the throat; the band above
assert Z_BASE >= 1.0, "lower_tray_height reaches the bin floor"
assert 0 < Z_CHAMFER < Z_RIM - 2, "the lower tub's top must be above the throat"
TANS = tuple(math.tan(math.radians(a)) for a in (FRONT_DRAFT, REAR_DRAFT, SIDE_DRAFT, SIDE_DRAFT))
# Built in the RHD layout; for LHD against the mirrored bin, so that `handed` (which mirrors
# the finished parts) lands them in the real bin.
BIN_MIRROR = not RHD
TUB = bg.DraftedBox(*bg.fit_box(Z_BASE, bg.THROAT_Z, TANS, FIT_CLEARANCE, mirror=BIN_MIRROR),
                    z_ref=Z_CHAMFER, tans=TANS, radius=CORNER_RADIUS)
Z_BOSS = Z_RIM - SHOULDER_HEIGHT                    # boss body top; shoulder up to Z_RIM
LUG_THICKNESS = UPPER_TRAY_HEIGHT - LUG_CBORE_DEPTH # 20.5
SLEEVE_H = LUG_THICKNESS + BUSHING_AXIAL_PLAY       # 20.9
BUSHING_BORE = PIVOT_SCREW_DIA + 0.3
SLEEVE_OD = LUG_BORE - BUSHING_CLEARANCE
Z_SLEEVE_TOP = Z_RIM + AXIAL_GAP + SLEEVE_H         # screw head seat, 68.9
FIT_RING_Z0 = RING_FROM_Z - Z_BASE
assert FIT_RING_Z0 > FLOOR_THICKNESS, "the fit ring reaches the lower tub's floor"


def inner_box(z):
    """(x_front, x_rear, y_left, y_right) of the lower tub's cavity at height z, before the
    strip relief (side_wall_in has it)."""
    return TUB.bounds(z, WALL_THICKNESS)


def relief(wall=0.0):
    """The strip relief in the lower tub's frame: its outside (wall = 0), or the inside of a
    wall `wall` thick that follows it. It leans like the side walls."""
    return bd.Pos(0, 0, -Z_BASE) * bg.strip_relief(
        FIT_CLEARANCE, Z_BASE - 2, Z_BASE + Z_RIM + 4, tan=TANS[2], z_ref=Z_BASE + Z_RIM,
        wall=wall, mirror=BIN_MIRROR)


def side_wall_in(x, z, side):
    """|y| of the inner side wall on `side` at x, height z, the strip relief included (behind
    the relief's front taper)."""
    _, _, yl, yr = inner_box(z)
    y = yr if side > 0 else -yl
    if x >= bg.STRIP_FRONT_X - FIT_CLEARANCE:
        d = bg.strip_line_d(x) + FIT_CLEARANCE + WALL_THICKNESS + (Z_RIM - z) * TANS[2]
        y = min(y, side * bg.strip_y(d, x, side, BIN_MIRROR))
    return y


X_FRONT_IN, X_REAR_IN, Y_LEFT_IN, Y_RIGHT_IN = inner_box(FLOOR_THICKNESS)   # cavity at the floor
# RHD: rear, passenger side; set from the walls at the boss top (the rear wall leans 17 deg,
# so lower down the boss runs into the wall), the side wall where the strip relief moves it in
_, _X_REAR_BOSS, _, _ = inner_box(Z_BOSS)
_Y_LEFT_BOSS = -side_wall_in(_X_REAR_BOSS, Z_BOSS, -1)
PIVOT = (_X_REAR_BOSS - PIVOT_INSET, _Y_LEFT_BOSS + PIVOT_INSET)


# ---------------------------------------------------------------- helpers
def box_between(x, y, z):
    return bd.Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * bd.Box(
        x[1] - x[0], y[1] - y[0], z[1] - z[0])


def cyl(r, z0, z1, xy=(0.0, 0.0)):
    return bd.Pos(xy[0], xy[1], z0) * bd.Cylinder(
        r, z1 - z0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))


def at_pivot(shape, angle=0.0):
    """A shape drawn about the origin, turned by `angle` and moved onto the pivot axis."""
    return bd.Pos(PIVOT[0], PIVOT[1], 0) * bd.Rot(0, 0, angle) * shape


def radial_box(r0, r1, width, z0, z1, angle):
    """A block from radius r0 to r1 about the pivot, `width` wide, pointing at `angle` deg."""
    return at_pivot(box_between((r0, r1), (-width / 2, width / 2), (z0, z1)), angle)


def handed(shape):
    """The RHD layout as drawn, or its mirror image across the car's centre line for LHD."""
    return shape if RHD else bd.mirror(shape, bd.Plane.XZ)


def one_solid(shape, name):
    solids = shape.solids()
    assert len(solids) == 1, f"{name} is {len(solids)} solids"
    return solids[0]


def finish(part, label, color, material):
    part.label = label
    part.color = color
    if material is not None:
        part.material = material
    return part


def fdm_plastic(nylon=False):
    from bd_materials import plastics
    from bd_materials.processes import fdm
    make = plastics.nylon if nylon else plastics.petg
    return make(process=fdm(layer_height_mm=0.2))


# ---------------------------------------------------------------- lower tub
def cavity(z0, z1):
    return TUB.loft(z0, z1, WALL_THICKNESS) - relief(WALL_THICKNESS)


def mid_wall(z0, z1):
    """The tub's outline through the middle of its wall: clips what is fused to the wall."""
    return TUB.loft(z0, z1, WALL_THICKNESS / 2) - relief(WALL_THICKNESS / 2)


def bin_clip():
    """The scanned bin less the clearance, in the tub's frame, carried straight up from a row
    under the curl (bg.band_clip_z): the band above the throat is cut to it."""
    return bd.Pos(0, 0, -Z_BASE) * bg.cavity_loft(bg.THROAT_Z - 1, bg.band_clip_z(Z_BASE + Z_RIM),
                                                  grow=-(FIT_CLEARANCE - 0.02), extend=40,
                                                  mirror=BIN_MIRROR)


def ledge_rim():
    """The rim on the ledges (bg.ledge_block), whole across the opening, in the tub's frame."""
    return bd.Pos(0, 0, -Z_BASE) * bg.ledge_block(LEDGE_GAP, FIT_CLEARANCE, Z_BASE + Z_RIM,
                                                  rear=FIT_CLEARANCE - 0.02, mirror=BIN_MIRROR)


def tab_notches():
    return bd.Pos(0, 0, -Z_BASE) * bg.strip_tab_notches(LEDGE_GAP, Z_BASE + Z_RIM, mirror=BIN_MIRROR)


def outer_body():
    """The tub up to the throat, then a band flaring out at 45 deg to the cavity; the strip
    relief cut from both sides, and the rim on the ledges."""
    band = TUB.flare(Z_CHAMFER, Z_RIM) & bin_clip()
    body = TUB.loft(0.0, Z_CHAMFER) + band - relief()
    return one_solid(body.fuse(ledge_rim()).clean(), "outer body")


def notch_tool():
    x1 = inner_box(Z_RIM)[0] + 6
    tool = box_between((-BIG, x1), (-NOTCH_WIDTH / 2, NOTCH_WIDTH / 2),
                       (Z_RIM - NOTCH_DEPTH, Z_RIM + 5))
    bottom = tool.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0]
    return tool.fillet(NOTCH_RADIUS, bottom)


def bed_trim(shape):
    """Trim the rear of the band's top to fit a BED_SIZE bed (the rear band is the wide one:
    the rear wall leans 17 deg and rounds over above the throat). Usually nothing to trim."""
    bb = shape.bounding_box()
    if bb.size.X <= BED_SIZE - 1:
        return shape
    x1 = bb.min.X + BED_SIZE - 1
    return one_solid(shape & box_between((-BIG, x1), (-BIG, BIG), (-1, BIG)), "bed trim")


def lower_shell():
    """Drafted tub, band, ledge rim, strip relief, latch notch, rounded rim; then the tabs'
    notches (after the fillet: the hooks behind them are too thin to round)."""
    body = outer_body() - cavity(FLOOR_THICKNESS, Z_RIM + 2) - notch_tool()
    body = one_solid(body, "lower shell")
    # along the strip relief the rim is one wall thickness wide: two rounds of half of it
    # would meet in a full round, which the kernel refuses
    r = min(RIM_FILLET, 0.45 * WALL_THICKNESS)
    body = bed_trim(bg.fillet_top(body, Z_RIM, r))
    return one_solid(body - tab_notches(), "lower shell")


def pivot_boss():
    """Corner boss: a quarter round toward the bay, squared into the two walls."""
    r = BOSS_OD / 2
    px, py = PIVOT
    z0 = FLOOR_THICKNESS - 0.01
    fill = (cyl(r, z0, Z_BOSS, PIVOT)
            + box_between((px - r, BIG), (-BIG, py), (z0, Z_BOSS))
            + box_between((px, BIG), (-BIG, py + r), (z0, Z_BOSS)))
    boss = fill & mid_wall(z0, Z_BOSS)
    shoulder = cyl(SHOULDER_OD / 2, Z_BOSS - 0.01, Z_RIM, PIVOT)
    # hard-stop rib on the boss rim: fused to the shoulder below it, 0.3 clear of the
    # bushing flange above it, reaching STOP_ENGAGE into the upper tray's arc groove. It
    # stands 1 mm proud of the boss (a 2.2 mm wall), carried by the gusset under it, which
    # is as wide as the rib and rises to the boss top
    rib = (radial_box(SHOULDER_OD / 2 - 0.01, STOP_R[1], STOP_WIDTH, Z_BOSS - 0.01, Z_RIM, STOP_ANGLE)
           + radial_box(STOP_R[0], STOP_R[1], STOP_WIDTH, Z_RIM - 0.01,
                        Z_SWING + STOP_ENGAGE, STOP_ANGLE))
    gussets = []
    for angle in (90.0, 135.0, 180.0):
        if angle == STOP_ANGLE:
            t, pts = STOP_WIDTH, [(0, z0), (r + GUSSET_REACH, z0), (STOP_R[1], Z_BOSS), (0, Z_BOSS)]
        else:
            t, pts = GUSSET_T, [(0, z0), (r + GUSSET_REACH, z0), (r, GUSSET_TOP), (0, GUSSET_TOP)]
        wire = bd.Wire.make_polygon([bd.Vector(x, -t / 2, z) for x, z in pts], close=True)
        g = bd.extrude(bd.Face(wire), amount=t, dir=(0, 1, 0))
        gussets.append(at_pivot(g, angle))
    return [boss, shoulder, rib, *gussets]


def pivot_bores():
    """Stepped bore: heat-set insert seat from the shoulder top, screw relief below it."""
    z_insert = Z_RIM - HEATSET_DEPTH
    return [cyl(HEATSET_INSERT_OD / 2, z_insert, Z_RIM + 1, PIVOT),
            cyl(SCREW_RELIEF_DIA / 2, z_insert - SCREW_RELIEF_DEPTH, z_insert + 0.01, PIVOT)]


# centre line: the narrow bay is NARROW_BAY_WIDTH wide at the floor by the pivot, where the strip
# relief has moved the side wall in (it widens toward the front, where the relief ends)
Y_PARTITION = -side_wall_in(PIVOT[0], FLOOR_THICKNESS, -1) + NARROW_BAY_WIDTH + WALL_THICKNESS / 2
CORNER_FD = (X_FRONT_IN, Y_RIGHT_IN)                            # front, driver-side corner


def internal_walls():
    z0 = FLOOR_THICKNESS - 0.01
    walls = []
    # partition: narrow passenger-side bay | primary bay, stopped below the rim
    z1 = Z_RIM - PARTITION_DROP
    part = box_between((-BIG, BIG), (Y_PARTITION - WALL_THICKNESS / 2,
                                     Y_PARTITION + WALL_THICKNESS / 2), (z0, z1))
    walls.append(part & mid_wall(z0, z1))
    # angled corner pocket in the front driver-side corner
    cx, cy = CORNER_FD
    z1 = FLOOR_THICKNESS + POCKET_WALL_HEIGHT
    wall = (bd.Pos(cx + POCKET_LEG / 2, cy - POCKET_LEG / 2, (z0 + z1) / 2) * bd.Rot(0, 0, 45)
            * bd.Box(POCKET_LEG * math.sqrt(2) + 30, WALL_THICKNESS, z1 - z0))
    walls.append(wall & mid_wall(z0, z1))
    # curved coin / card separator ribs, centred on the corner
    z1 = FLOOR_THICKNESS + POCKET_RIB_HEIGHT
    for r in POCKET_RIB_RADII:
        ring = cyl(r + RIB_T / 2, z0, z1, CORNER_FD) - cyl(r - RIB_T / 2, z0 - 1, z1 + 1, CORNER_FD)
        walls.append(ring & mid_wall(z0, z1))
    return walls


def rib_end(y_edge, inset):
    """How far rearward a floor rib whose outer edge is at y_edge (+Y side) runs before the
    strip relief, moved in by `inset` at the floor, crosses that edge: the rib ends square
    there, rather than in a sliver along the relief's shallow slant."""
    t = bg.STRIP_RELIEF_TAPER
    xs = bg.STRIP_FRONT_X - FIT_CLEARANCE - inset * (math.hypot(1.0, t) - t)
    dz = (Z_RIM - FLOOR_THICKNESS) * TANS[2]

    def face_y(x):
        d = bg.strip_line_d(max(x, xs)) + FIT_CLEARANCE + inset + dz - max(0.0, xs - x) / t
        return bg.strip_y(d, x, 1, BIN_MIRROR)

    x = BIG / 2
    while x > -BIG / 2 and face_y(x) < y_edge:
        x -= 0.25
    return x


def floor_ribs():
    """Longitudinal anti-slip ribs over the primary bay, clear of the corner pocket and, at
    their rear ends, of the strip relief."""
    hw = Y_RIGHT_IN - FLOOR_RIB_MARGIN
    inset = WALL_THICKNESS + FLOOR_RIB_MARGIN       # the floor less the margin, strip relief cut
    slab = TUB.loft(FLOOR_THICKNESS, FLOOR_THICKNESS + 1, inset) - relief(inset)
    region = bd.Pos(0, 0, -FLOOR_THICKNESS) * slab.faces().sort_by(bd.Axis.Z)[0]
    y_min = Y_PARTITION + WALL_THICKNESS / 2 + FLOOR_RIB_MARGIN
    region = (region & (bd.Pos(0, (y_min + BIG) / 2) * bd.Rectangle(2 * BIG, BIG - y_min).face())).faces()[0]
    cx, cy = CORNER_FD
    s = POCKET_LEG + (WALL_THICKNESS / 2 + FLOOR_RIB_MARGIN) * math.sqrt(2)
    ribs = []
    y = y_min + FLOOR_RIB_WIDTH / 2
    while y + FLOOR_RIB_WIDTH / 2 <= hw:
        # square ends clear of the angled pocket wall: x + (cy - y) > cx + s over the rib
        x0 = max(cx + s - (cy - (y + FLOOR_RIB_WIDTH / 2)), -BIG)
        x1 = rib_end(y + FLOOR_RIB_WIDTH / 2, inset)
        strip = bd.Pos((x0 + x1) / 2, y) * bd.Rectangle(x1 - x0, FLOOR_RIB_WIDTH).face()
        for f in (strip & region).faces():
            ribs.append(bd.extrude(bd.Pos(0, 0, FLOOR_THICKNESS - 0.01) * f,
                                   amount=FLOOR_RIB_HEIGHT + 0.01, dir=(0, 0, 1)))
        y += FLOOR_RIB_PITCH
    return ribs


# ---------------------------------------------------------------- upper tray (local Z = 0)
H = UPPER_TRAY_HEIGHT
# outline: the lower tub's outer outline at its top (inside the bin opening)
U_OUTLINE = bd.Pos(0, 0, -Z_RIM) * TUB.section(Z_RIM)
U_XF, U_XR, U_YL, U_YR = TUB.bounds(Z_RIM, WALL_THICKNESS)     # inner walls
U_CY = (U_YL + U_YR) / 2
UPPER_LENGTH = U_XR - U_XF + 2 * WALL_THICKNESS
UPPER_WIDTH = U_YR - U_YL + 2 * WALL_THICKNESS
X_DIV = U_XR - COIN_COLUMN                          # coin / card column | main pad
X_COIN = (X_DIV + U_XR) / 2 + 1.5
FRONT_RAIL_X = U_XF + FRONT_BAY_DEPTH
PEN_BLOCK_X0 = U_XF + PEN_BLOCK_FROM_FRONT
SPLIT_RAIL_Y = U_CY + SPLIT_RAIL_DY
CABLE_SLOT_YS = tuple(U_CY + dy for dy in CABLE_SLOT_DYS)
assert X_DIV - PEN_BLOCK_X0 >= PEN_L + 2, "pen trough longer than its block"


REAR_TRIM_SLOPE = math.tan(math.radians(39.0))     # the rear trim, up from the step's top


def rim_obstacle_z(px, py):
    """How high the bin's top stands at (px, py), or None inside its opening (docs section 11):
    over the rear ledge (back to the step, its corners rounded) the ledge; behind the step the
    rear trim, sloping up; beside the side walls their crest; past the front lip its crest.
    The deck beyond the side walls is not measured: taken as no higher than their crest."""
    bx_front, bx_rear, left, right = bg.walls(bg.RIM_Z, BIN_MIRROR)
    between = left(px) <= py <= right(px)
    if between and bx_front <= px <= bx_rear:
        return None
    if between and bx_rear < px <= bg.LEDGE_X:
        r = bg.LEDGE_RADIUS
        cx = bg.LEDGE_X - r
        yl, yr = left(cx) + r, right(cx) - r
        if px <= cx or math.hypot(px - cx, py - min(max(py, yl), yr)) <= r:
            return bg.LEDGE_Z
    if px >= bg.LEDGE_X:
        return bg.CREST_TOP_Z + (px - bg.LEDGE_X) * REAR_TRIM_SLOPE
    return bg.crest_z(max(px, bx_front))


def swing_crest_z():
    """The highest the bin's top stands under the upper tray, from closed to the hard stop: its
    outline (the lower tub's outline at its top) sampled every 2 mm and 1 deg, at the points
    outside the bin's opening."""
    xf, xr, yl, yr = TUB.bounds(Z_RIM)
    pts = []
    for (x0, y0), (x1, y1) in (((xf, yl), (xr, yl)), ((xr, yl), (xr, yr)),
                               ((xr, yr), (xf, yr)), ((xf, yr), (xf, yl))):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 2.0))
        pts += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    top = 0.0
    for a in range(int(SWING_MAX) + 1):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        for x, y in pts:
            dx, dy = x - PIVOT[0], y - PIVOT[1]
            z = rim_obstacle_z(PIVOT[0] + dx * c - dy * s, PIVOT[1] + dx * s + dy * c)
            if z is not None:
                top = max(top, z)
    return top


SWING_CREST_Z = swing_crest_z()
assert Z_BASE + Z_SWING >= SWING_CREST_Z + SWING_CLEARANCE, (
    f"the upper tray swings over the rim crest at {SWING_CREST_Z:.2f} with "
    f"{Z_BASE + Z_SWING - SWING_CREST_Z:.2f} mm: raise top_above_rim to "
    f"{TOP_ABOVE_RIM + SWING_CREST_Z + SWING_CLEARANCE - Z_BASE - Z_SWING:.1f}")


def coin_centres():
    """Wells along the pivot-side (rear) edge, from the pivot toward the driver's side."""
    r0 = COIN_IDS[0] / 2
    # first well clear of the counterbore by a wall: distance >= r0 + cbore + wall
    reach = r0 + LUG_CBORE_D / 2 + 2.4
    dx = X_COIN - PIVOT[0]
    y = PIVOT[1] + math.sqrt(reach ** 2 - dx ** 2)
    out = []
    for i, d in enumerate(COIN_IDS):
        if i:
            y += COIN_IDS[i - 1] / 2 + COIN_WEB + d / 2
        out.append((X_COIN, y, d / 2))
    return out


COINS = coin_centres()
Y_CARD = COINS[-1][1] + COINS[-1][2] + COIN_WEB     # coin platform | card block


def stop_groove():
    """Arc groove in the lug's underside the stop rib travels in: its ends are the stops."""
    r0, r1 = STOP_R[0] - STOP_GROOVE_CLEAR, STOP_R[1] + STOP_GROOVE_CLEAR
    z1 = STOP_GROOVE_DEPTH
    # section in (radius, z): square sides, then a 45 deg gable roof, so the groove prints
    # without support with the tray floor-down
    pts = [(r0, -1.0), (r1, -1.0), (r1, z1), ((r0 + r1) / 2, z1 + (r1 - r0) / 2), (r0, z1)]

    def section(y):
        return bd.Face(bd.Wire.make_polygon([bd.Vector(x, y, z) for x, z in pts], close=True))

    # the rib, seen from the tray, sits at STOP_ANGLE - swing: from 0 to SWING_MAX. Each
    # end is the rib's own block, so the stop faces are flat and meet the rib's flat sides
    end = bd.extrude(section(-STOP_WIDTH / 2), amount=STOP_WIDTH, dir=(0, 1, 0))
    arc = bd.revolve(section(0.0), bd.Axis.Z, SWING_MAX)
    return [at_pivot(end, STOP_ANGLE), at_pivot(end, STOP_ANGLE - SWING_MAX),
            at_pivot(arc, STOP_ANGLE - SWING_MAX)]


def upper_body():
    outer = bd.extrude(U_OUTLINE, amount=H)
    inner = bd.Pos(0, 0, FLOOR_THICKNESS - Z_RIM) * bd.extrude(TUB.section(Z_RIM, WALL_THICKNESS), amount=H)
    return outer, outer - inner


def handle_block(outer):
    """Finger handle on the front edge: an island with a vertical R4 finger cut-out."""
    bx, by = HANDLE_BLOCK
    block = box_between((-BIG, U_XF + bx), (U_CY - by / 2, U_CY + by / 2), (0, H)) & outer
    cx = U_XF + 3.0 + HANDLE_CUT[0] / 2
    cut = bd.extrude(bd.Pos(cx, U_CY, -1) * bd.RectangleRounded(*HANDLE_CUT).face(),
                     amount=H + 2, dir=(0, 0, 1))
    block = one_solid(block - cut, "handle block")
    lip = [e for e in block.edges()
           if abs(e.bounding_box().min.Z - H) < 1e-6 and abs(e.bounding_box().max.Z - H) < 1e-6
           and abs(e.center().X - cx) < HANDLE_CUT[0] / 2 + 0.01
           and abs(e.center().Y - U_CY) < HANDLE_CUT[1] / 2 + 0.01]
    return block.fillet(HANDLE_LIP, lip)


def card_block(outer):
    xs = [X_DIV + (U_XR - X_DIV) * k / 3 for k in range(4)]
    xs[-1] = BIG
    steps = [box_between((xs[k], xs[k + 1] + (0.01 if k < 2 else 0)), (Y_CARD, BIG),
                         (0, CARD_STEP_TOPS[k])) for k in range(3)]
    block = steps[0] + steps[1] + steps[2]
    block = block & outer
    slots = []
    y_mid = (Y_CARD + U_YR) / 2
    for k in range(3):
        x_mid = (X_DIV + (U_XR - X_DIV) * (k + 0.5) / 3) - 1.5   # leans toward the rear
        slot = bd.Box(CARD_SLOT_W, CARD_SLOT_L, 40,
                      align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
        slots.append(bd.Pos(x_mid, y_mid, CARD_SLOT_FLOOR) * bd.Rot(0, CARD_TILT, 0) * slot)
    return block, slots


# ---------------------------------------------------------------- models
@model
def lower_console_tray():
    body = lower_shell()
    body = body.fuse(*pivot_boss(), *internal_walls(), *floor_ribs()).clean()
    body = body - pivot_bores()
    body = one_solid(body, "lower tray")
    bb = body.bounding_box()
    assert max(bb.size.X, bb.size.Y) < BED_SIZE, f"lower tray {bb.size} over the bed"
    assert abs(bb.max.Z - (Z_SWING + STOP_ENGAGE)) < 0.01, bb
    return finish(handed(body), "lower_console_tray", LOWER_COLOR, fdm_plastic())


@model
def swing_out_upper_tray():
    """Printed as modelled: floor on Z = 0, XY as it sits closed over the lower tub."""
    outer, body = upper_body()
    adds = []
    # corner pivot lug and the coin platform it is part of (flush with the rim)
    adds.append(cyl(LUG_OD / 2, 0, H, PIVOT) & outer)
    adds.append(box_between((X_DIV, BIG), (-BIG, Y_CARD), (0, H)) & outer)
    cards, slots = card_block(outer)
    adds.append(cards)
    # pen trough block along the driver-side long edge
    adds.append(box_between((PEN_BLOCK_X0, X_DIV + 0.01), (U_YR - PEN_W - 6.0, BIG),
                            (0, PEN_BLOCK_TOP)) & outer)
    # low separator rails
    adds.append(box_between((FRONT_RAIL_X - RAIL_T / 2, FRONT_RAIL_X + RAIL_T / 2), (-BIG, BIG),
                            (0, FLOOR_THICKNESS + RAIL_HEIGHT)) & outer)
    adds.append(box_between((-BIG, FRONT_RAIL_X), (SPLIT_RAIL_Y - RAIL_T / 2, SPLIT_RAIL_Y + RAIL_T / 2),
                            (0, FLOOR_THICKNESS + RAIL_HEIGHT)) & outer)
    adds.append(handle_block(outer))
    body = body.fuse(*adds).clean()

    cuts = []
    # pivot: through-bore for the bushing sleeve, counterbore for the screw head
    cuts.append(cyl(LUG_BORE / 2, -1, LUG_THICKNESS, PIVOT))
    cuts.append(cyl(LUG_CBORE_D / 2, LUG_THICKNESS - 0.01, H + 1, PIVOT))
    cuts += stop_groove()
    # coin wells with crescent thumb cut-outs on the side facing the main pad
    for cx, cy, r in COINS:
        cuts.append(cyl(r, H - COIN_DEPTH, H + 1, (cx, cy)))
        cuts.append(cyl(THUMB_R, H - THUMB_DEPTH, H + 1, (cx - r + 1.0, cy)))
    cuts += slots
    # pen trough: a U channel with round ends, 16 wide x 140 long
    pr = PEN_W / 2
    px = (PEN_BLOCK_X0 + X_DIV) / 2
    py = U_YR - PEN_W / 2 - 3.0
    length = PEN_L - PEN_W
    cuts.append(bd.Pos(px, py, PEN_BLOCK_TOP) * bd.Rot(0, 90, 0) * bd.Cylinder(pr, length))
    for sx in (-1, 1):
        cuts.append(bd.Pos(px + sx * length / 2, py, PEN_BLOCK_TOP) * bd.Sphere(pr))
    # cable / strap pass-throughs in the floor along the coin column's divider wall
    for y in CABLE_SLOT_YS:
        cuts.append(bd.extrude(bd.Pos(X_DIV - 2.5 - CABLE_SLOT[0] / 2, y, -1)
                               * bd.SlotOverall(CABLE_SLOT[1], CABLE_SLOT[0], rotation=90).face(),
                               amount=FLOOR_THICKNESS + 2, dir=(0, 0, 1)))
    body = one_solid(body - cuts, "upper tray")
    size = body.bounding_box().size
    assert abs(size.X - UPPER_LENGTH) < 0.01 and abs(size.Y - UPPER_WIDTH) < 0.01 \
        and abs(size.Z - H) < 0.01, size
    return finish(handed(body), "swing_out_upper_tray", UPPER_COLOR, fdm_plastic())


def bushing_shape():
    """Flanged sleeve about the origin, flange down on Z = 0."""
    flange = cyl(BUSHING_FLANGE_OD / 2, 0, AXIAL_GAP)
    sleeve = cyl(SLEEVE_OD / 2, AXIAL_GAP - 0.01, AXIAL_GAP + SLEEVE_H)
    return one_solid(flange + sleeve - cyl(BUSHING_BORE / 2, -1, AXIAL_GAP + SLEEVE_H + 1),
                     "bushing")


@model
def pivot_bushing():
    return finish(bushing_shape(), "pivot_bushing", BUSHING_COLOR, fdm_plastic(nylon=True))


def hardware():
    """M5 x 30 button-head screw and M5 heat-set insert, in place on the pivot (RHD frame)."""
    from bd_materials import metals
    z_head = Z_SLEEVE_TOP
    head = cyl(SCREW_HEAD_D / 2, z_head, z_head + SCREW_HEAD_H)
    head = head.fillet(1.2, head.edges().group_by(bd.Axis.Z)[-1])
    hexagon = bd.extrude(bd.Pos(0, 0, z_head + SCREW_HEAD_H - 1.6) * bd.RegularPolygon(1.75, 6).face(),
                         amount=2, dir=(0, 0, 1))
    screw = head + cyl(PIVOT_SCREW_DIA / 2, z_head - SCREW_LEN, z_head + 0.01) - hexagon
    screw = finish(at_pivot(one_solid(screw, "screw")), "m5x30_button_screw", SCREW_COLOR,
                   metals.stainless())
    insert = (cyl(HEATSET_INSERT_OD / 2, Z_RIM - HEATSET_DEPTH, Z_RIM)
              - cyl(PIVOT_SCREW_DIA / 2, Z_RIM - HEATSET_DEPTH - 1, Z_RIM + 1))
    insert = finish(at_pivot(one_solid(insert, "insert")), "m5_heatset_insert", INSERT_COLOR,
                    metals.brass())
    return screw, insert


def assembly(angle, label):
    lower = lower_console_tray().shape
    upper = swing_out_upper_tray().shape
    bushing = pivot_bushing().shape
    if not RHD:                      # place in the RHD frame, mirror the whole at the end
        lower, upper = bd.mirror(lower, bd.Plane.XZ), bd.mirror(upper, bd.Plane.XZ)
    upper = bd.Pos(0, 0, Z_SWING) * upper
    upper = at_pivot(bd.Pos(-PIVOT[0], -PIVOT[1], 0) * upper, angle)
    bushing = at_pivot(bd.Pos(0, 0, Z_RIM) * bushing)
    screw, insert = hardware()
    parts = []
    for shape, name, color in ((lower, "lower_console_tray", LOWER_COLOR),
                               (upper, "swing_out_upper_tray", UPPER_COLOR),
                               (bushing, "pivot_bushing", BUSHING_COLOR),
                               (screw, screw.label, SCREW_COLOR),
                               (insert, insert.label, INSERT_COLOR)):
        shape = handed(shape)
        shape.label, shape.color = name, color
        parts.append(shape)
    return bd.Compound(children=parts, label=label)


@model
def cantilever_assembly_closed():
    asm = assembly(0.0, "cantilever_assembly_closed")
    size = asm.bounding_box().size
    assert abs(size.Z - TOTAL_HEIGHT) < 0.01, size
    return asm


@model
def cantilever_assembly_open():
    return assembly(min(max(SWING_ANGLE_DEG, 0.0), SWING_MAX), "cantilever_assembly_open")


@model
def fit_test_ring():
    """The top of the lower tub's shell down past the strips: ledge rim, tab notches, strip
    relief, band, latch notch."""
    z0 = FIT_RING_Z0
    ring = lower_shell() & box_between((-BIG, BIG), (-BIG, BIG), (z0, Z_RIM + 1))
    ring = bd.Pos(0, 0, -z0) * one_solid(ring, "fit ring")
    return finish(handed(ring), "fit_test_ring", LOWER_COLOR, fdm_plastic())


if __name__ == "__main__":
    fit_test_ring()
    lower_console_tray()
    swing_out_upper_tray()
    pivot_bushing()
    cantilever_assembly_closed()
    cantilever_assembly_open()
