"""Concept 4 (after `docs/references/InternalTray.avif`): a two-layer organizer for the
centre-armrest bin of the Kia Sorento 2026, India spec (MQ4 facelift, RHD). This script holds
the lower layer so far.

The lower tray stands on the bin's felt floor, full length, well under the slotted strips;
the upper layer, a half-length tray along the rear half, would hang from the strips' tabs over
it, like the factory sliding tray (not modelled yet). The tray is a tub whose walls lean like
the bin's (front 5 deg, rear 17 deg, sides 2 deg), the largest one that stays `fit_clearance`
inside the scanned cavity (`src/reference_bin_cavity/`, `docs/measurements.md` sections 5 and
11) from the felt to its top; its bottom edge is chamfered (`bottom_chamfer` high, no wall
facing the plate at under 45 deg) to clear the floor fillet under the felt. `tray_height` (bin height of its top) leaves `TOP_TRAY_ROOM` under the strips' fins
(Z 176.5) for the upper tray; the upper tray's depth is not decided yet.

Layout, as in the photo (vertical dividers, `divider_drop` under the rim):
  - a full-length bay along one side wall (`long_bay_width`), the car's right as photographed
    (`long_bay_on_right` = 0 puts it on the left);
  - the rest split across at `front_bay_length` from the front wall: a rear bay, and in front
    of it two bays side by side, split lengthwise at `front_split`.
The photo's small round knob on top of the long divider is left out.

Frame (mm, +Z up, tray floor on Z = 0, printed as modelled):
  -X  front of the car (console buttons)                 +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  X = Y = 0 on the bin's throat centre, as in the cavity model; the tray's underside is
  Z_BASE above the bin's felt floor.
Process: FDM, PETG.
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
TRAY_HEIGHT = model.param("tray_height", 120.0, min=40, max=170, unit="mm")
Z_BASE = model.param("z_base", 0.0, min=0, max=5, unit="mm")      # underside over the felt's mean
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0.5, max=4, unit="mm")
FRONT_DRAFT = model.param("front_draft", 5.0, min=0, max=10, unit="deg")
REAR_DRAFT = model.param("rear_draft", 17.0, min=0, max=25, unit="deg")
SIDE_DRAFT = model.param("side_draft", 2.0, min=0, max=6, unit="deg")
WALL_THICKNESS = model.param("wall_thickness", 2.0, min=1.2, max=4, unit="mm")
FLOOR_THICKNESS = model.param("floor_thickness", 2.0, min=1.2, max=5, unit="mm")
OUTER_CORNER_RADIUS = model.param("outer_corner_radius", 8.0, min=4, max=20, unit="mm")
BOTTOM_CHAMFER = model.param("bottom_chamfer", 3.0, min=1, max=8, unit="mm")   # its height
BED_SIZE = model.param("bed_size", 256.0, min=200, max=400, unit="mm")

# Layout
LONG_BAY_ON_RIGHT = model.param("long_bay_on_right", 1, min=0, max=1)
LONG_BAY_WIDTH = model.param("long_bay_width", 55.0, min=30, max=100, unit="mm")
FRONT_BAY_LENGTH = model.param("front_bay_length", 100.0, min=40, max=140, unit="mm")
FRONT_SPLIT = model.param("front_split", 0.5, min=0.2, max=0.8)
DIVIDER_THICKNESS = model.param("divider_thickness", 2.0, min=1.2, max=4, unit="mm")
DIVIDER_DROP = model.param("divider_drop", 2.0, min=0.5, max=10, unit="mm")
INTERNAL_FILLET = model.param("internal_fillet", 3.0, min=1, max=5, unit="mm")

RIM_FILLET = 0.8
TRAY_COLOR = "#2B2D30"
BIG = 400.0

# ---------------------------------------------------------------- derived numbers
Z_TOP = Z_BASE + TRAY_HEIGHT                         # bin height of the tray's top
TOP_TRAY_ROOM = bg.STRIP_FIN_Z - Z_TOP               # under the strips, for the upper tray
assert Z_TOP < bg.STRIP_FIN_Z - 10, f"the tray's top ({Z_TOP}) is within 10 mm of the strips"
TANS = tuple(math.tan(math.radians(a)) for a in (FRONT_DRAFT, REAR_DRAFT, SIDE_DRAFT, SIDE_DRAFT))
# the tub: the largest drafted box fit_clearance inside the bin from its underside to its top
TUB = bg.DraftedBox(*bg.fit_box(Z_BASE, Z_TOP, TANS, FIT_CLEARANCE),
                    z_ref=TRAY_HEIGHT, tans=TANS, radius=OUTER_CORNER_RADIUS)
Z_DIV = TRAY_HEIGHT - DIVIDER_DROP                   # divider tops
SIDE = 1.0 if LONG_BAY_ON_RIGHT else -1.0            # the long bay's side


def inner_box(z):
    """(x_front, x_rear, y_left, y_right) of the tray's inside at height z."""
    return TUB.bounds(z, WALL_THICKNESS)


def cavity(z0, z1):
    return TUB.loft(z0, z1, WALL_THICKNESS)


# Layout at floor level (the dividers stand vertical; the walls lean out above them)
X_FRONT_IN, X_REAR_IN, Y_LEFT_IN, Y_RIGHT_IN = inner_box(FLOOR_THICKNESS)
Y_LONG_WALL = Y_RIGHT_IN if SIDE > 0 else Y_LEFT_IN
Y_OTHER_WALL = Y_LEFT_IN if SIDE > 0 else Y_RIGHT_IN
T2 = DIVIDER_THICKNESS / 2
Y_DIV1 = Y_LONG_WALL - SIDE * (LONG_BAY_WIDTH + T2)             # long divider
X_DIV2 = X_FRONT_IN + FRONT_BAY_LENGTH + T2                     # cross divider
SPLIT_SPAN = abs(Y_OTHER_WALL - Y_DIV1) - T2                    # front bays' width together
Y_DIV3 = Y_DIV1 - SIDE * (T2 + FRONT_SPLIT * (SPLIT_SPAN - DIVIDER_THICKNESS) + T2)   # front split
assert X_REAR_IN - (X_DIV2 + T2) >= 30, "the rear bay is under 30 mm long at the floor"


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
    # 17 deg) rises from it at just over 45 deg; the others rise steeper
    inset = BOTTOM_CHAMFER * (0.98 - max(TANS))
    outer = bd.loft([TUB.section(0.0, inset), TUB.section(BOTTOM_CHAMFER), TUB.section(TRAY_HEIGHT)],
                    ruled=True)
    body = outer - cavity(Z_DIV, TRAY_HEIGHT + 2) - [pocket(n) for n in BAYS]
    body = one_solid(body, "tray body")
    return bg.fillet_top(body, TRAY_HEIGHT, min(RIM_FILLET, 0.45 * WALL_THICKNESS))


# ---------------------------------------------------------------- models
@model
def lower_tray():
    body = one_solid(tray_body(), "lower tray")
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 0.01 and abs(bb.max.Z - TRAY_HEIGHT) < 0.01, f"tray bounds {bb}"
    assert max(bb.size.X, bb.size.Y) < BED_SIZE - 1, f"tray {bb.size} over the bed"
    print(f"lower_tray: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, top at bin Z "
          f"{Z_TOP:.1f}, {TOP_TRAY_ROOM:.1f} mm under the strips' fins for the upper tray")
    for name, (xr, yr) in BAYS.items():
        x0, x1 = max(xr[0], X_FRONT_IN), min(xr[1], X_REAR_IN)
        y0, y1 = max(yr[0], Y_LEFT_IN), min(yr[1], Y_RIGHT_IN)
        print(f"  {name}: {x1 - x0:.0f} x {y1 - y0:.0f} mm at the floor")

    from bd_materials import plastics
    from bd_materials.processes import fdm
    body.material = plastics.petg(process=fdm(layer_height_mm=0.2))
    body.color = TRAY_COLOR
    body.label = "lower_tray"
    return body


@model
def two_layer_assembly():
    """The organizer as it stands in the bin, tray floor on Z = 0: the lower tray so far."""
    tray = lower_tray().shape
    tray.label, tray.color = "lower_tray", TRAY_COLOR
    return bd.Compound(children=[tray], label="two_layer_assembly")


if __name__ == "__main__":
    lower_tray()
    two_layer_assembly()
