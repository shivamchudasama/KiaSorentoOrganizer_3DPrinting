"""Reference model (not a printed part): the centre-armrest bin of the Kia Sorento 2026,
India spec (MQ4 facelift, RHD), as scanned with a Creality structured-light scanner on 2026-12-05.

Use it to size and check organizer designs: a part that fits inside `bin_cavity` fits the
car's bin, and `cad model interference` against `bin_shell` shows where a design hits it.

Source: the Creality scan in `OriginalScan/` (a 0.6 mm mesh of the whole bin, walls to within
0.1-0.4 mm of a straight line), sliced exactly every few millimetres: `docs/measurements.md`,
section 11. It replaces the five iPhone scans of 2026-11-29 (section 6), which it shows were
2-4 mm short and up to 3 mm narrow, and had smoothed the rim into a flare it does not have. The
slotted strips along the rear half of both side walls (the factory tray's mount, first seen in the
photogrammetry scan of 2026-11-30, section 10) are measured from it too. Lid and factory tray are
not modelled (lid open, tray removed).

Frame (mm, +Z up), the same as the organizer designs:
  -X  front of the car (console buttons)                 +X  rear of the car (lid hinge)
  +Y  the car's right-hand side = driver's side in an RHD car
  Z = 0 on the felt floor; X = Y = 0 at the centre of the throat (Z = 175), the narrowest
  section a drop-in part must pass. Every wall leans outward going up, so a part that fits
  inside the cavity can be lowered straight in.
"""

import build123d as bd
from cad import model

import bin_geometry as bg

# ---------------------------------------------------------------- parameters
CORNER_RADIUS = model.param("corner_radius", bg.CORNER_RADIUS, min=0.5, max=10, unit="mm")
FLOOR_FILLET = model.param("floor_fillet", 3.0, min=0, max=8, unit="mm")
SHELL_WALL = model.param("shell_wall", 3.0, min=1, max=6, unit="mm")
FIT_CLEARANCE = model.param("fit_clearance", 1.5, min=0, max=5, unit="mm")

DECK_MARGIN = 20.0     # visual deck around the opening in bin_shell (not measured)

# The measured sections and the frame transform live in bin_geometry.py (shared with the
# designs). Each row is an exact section of the Creality mesh, levelled on the felt (pitch) and on
# the side walls (roll), centred on the throat: end walls as means over the middle 100 mm, side
# walls as straight lines evaluated 70 mm either side of the throat's mid-length; the bin widens
# ~7 mm toward the front over 140 mm. The rows are then made exactly symmetric about the throat's
# centre line (bg._symmetric; they were within ~0.5 mm already), so the plan is an isosceles
# trapezoid and both side walls lean out alike. The walls are not flat: the side walls stand
# upright for the bottom ~50 mm and then lean out 2-3.5 deg, the rear wall leans 16.3 deg and
# rounds over above ~180, the front wall leans 5.7 deg. Above ~190 every wall curls over into a
# rim bead. The table stops at RIM_Z (192.5), just under the lowest crest (the front lip); the
# model carries the cavity on up to the crest itself (bg.crest_z): a plane rising from 192.7 at
# the front lip to 197.8 at X 124 along the side walls, then climbing at the rear corners to the
# top of the step behind the rear ledge (201.5 at X 139). Above RIM_Z the cavity rises straight
# up from the RIM_Z section (the walls curl outward there), and at the rear it reaches back over
# the ledge (Z 192.5-193.9) to the step (bg.rim_rows).
#
# Wall step: a shallow ledge, 0.5-0.8 mm wide, runs along the front wall and both side walls 7.85
# mm under the crest and parallel to it (bg.step_z: 185.0 at the front wall, 187.5 at X 0); the
# walls lean below it and stand upright above it. The model joins a loft of the lower walls and one
# of the upper walls at that tilted plane (bg.lower_rows, bg.upper_rows), so the step stays sharp;
# the rear wall has none. Along the rear half the strips' pads stand in front of it.
#
# Slotted strips: three pads along the rear half of both side walls, standing 2.9-4.5 mm into the
# bin (deeper toward the rear) from a bevel at Z 177.6-187 up to a shelf at 188.2-190.7, parted by
# two gaps and flanked by fins down to 176.5. Four tabs per side stand up from the shelf to
# 192.5-194.2, each with a ~1.8 mm slot behind it, down to the shelf: the factory tray's hooks go
# there. bin_cavity, bin_shell and max_insert_envelope include them (bg.slot_strips); cavity_solid,
# which the gauges use, and bg.cavity_loft, which the designs use, do not (the Z175 gauge is cut
# clear of them with bg.strip_envelope). The crest is above every tab, so all three hold the tabs
# whole and the slots open to the top.
RIM_Z, SECTIONS, THROAT, THROAT_Z = bg.RIM_Z, bg.SECTIONS, bg.THROAT, bg.THROAT_Z
section_points = bg.section_points

CAVITY_COLOR = "#7FB3D5"
SHELL_COLOR = "#3A3D42"
ENVELOPE_COLOR = "#F5B041"


def section_face(row, grow=0.0):
    return bg.section_face(row, grow, radius=CORNER_RADIUS + max(grow, 0.0))


def section_face_r(row, grow, radius):
    return bg.section_face(row, grow, radius=radius + max(grow, 0.0))


def loft_sections(rows, grow=0.0, rim_rows=()):
    """A ruled loft through `rows`, then `rim_rows` (bg.rim_rows) with the ledge's corners."""
    faces = [section_face(r, grow) for r in rows]
    faces += [section_face_r(r, grow, bg.LEDGE_RADIUS) for r in rim_rows]
    return bd.loft(faces, ruled=True)


def cavity_body(grow=0.0, floor_z=0.0, z_top=bg.CREST_TOP_Z + 2.0, fillet=True):
    """The cavity from floor_z up to z_top (uncut by the crest), walls moved out by `grow`: the
    lower walls up to the wall step, the upper walls and the rim rows above it. Growing the walls
    in (grow < 0) raises the step by as much, as the material under it grows."""
    lower = loft_sections([(max(r[0], floor_z),) + r[1:] for r in bg.lower_rows()], grow)
    if fillet and FLOOR_FILLET > 0:
        floor_edges = lower.edges().filter_by_position(bd.Axis.Z, floor_z - 0.01, floor_z + 0.01)
        lower = bd.fillet(floor_edges, radius=FLOOR_FILLET)
    upper = loft_sections(bg.upper_rows(), grow, bg.rim_rows(z_top))
    step = bg.under_step(lift=-grow)
    return (lower & step) + (upper - step)


def cavity_solid(grow=0.0, floor_z=0.0):
    """The cavity from the floor up to the rim crest, walls moved out by `grow`."""
    return cavity_body(grow, floor_z) & bg.under_crest()


def opening_size(row):
    pts = section_points(row)
    xs = [p[0] for p in pts]
    return max(xs) - min(xs), pts[2][1] - pts[1][1], pts[3][1] - pts[0][1]


# ---------------------------------------------------------------- models
def check_strips(body, grow=0.0):
    """Asserts that `body` (a cavity, walls moved by `grow`) has the slotted strips cut from it:
    a pad and a fin are solid, the gap between pads and the same spot in the front half are air;
    at grow = 0 also a tab is solid, the slot behind it and the shelf between tabs are air.
    Probes are placed by their depth into the bin from the throat's wall line, on both sides."""
    for side in (1, -1):
        at = lambda d, x, z: bd.Vector(x, bg.strip_y(d, x, side), z)
        probe = 1.5 - grow
        assert not body.is_inside(at(probe, 70.0, 188.0)), "pad 2 should be cut from the cavity"
        assert not body.is_inside(at(probe, 37.5, 178.5 + grow)), "the fin by gap 1 should be cut"
        assert body.is_inside(at(probe, 41.2, 188.0 + grow)), "gap 1 should stay open"
        assert body.is_inside(at(probe, -60.0, 188.0)), "the front half has no strip"
        if grow == 0:
            x = 24.0                                   # mid tab 1
            assert not body.is_inside(at(1.1, x, 191.0)), "tab 1 should be cut"
            slot_d = (bg.STRIP_TABS[0][3] + bg.strip_wall_d(x)) / 2
            assert body.is_inside(at(slot_d, x, bg.strip_shelf_z(x) + 1.0)), "slot 1 should stay open"
            assert not body.is_inside(at(slot_d, x, bg.strip_shelf_z(x) - 1.0)), "slot 1 has a floor"
            assert body.is_inside(at(1.1, 68.0, bg.strip_shelf_z(68.0) + 1.0)), "shelf between tabs 2-3"
            x = 110.0                                  # mid tab 4, the highest: whole below the crest
            assert not body.is_inside(at(2.0, x, bg.STRIP_TABS[3][4] - 0.2)), "tab 4 should reach its top"
            assert body.is_inside(at(2.0, x, bg.STRIP_TABS[3][4] + 0.3)), "air above tab 4"


def check_step(body, grow=0.0):
    """Asserts that `body` has the wall step along the front wall and both side walls: a probe
    0.25 mm inside the upper wall is air just above the step and solid just below it."""
    lift = -grow
    _, _, left, right = bg.walls(188.0)                 # a table row of the upper walls
    for x in (-100.0, -60.0, -10.0):
        z = bg.step_z(x) + lift
        for y in (right(x) + grow - 0.25, left(x) - grow + 0.25):
            assert body.is_inside(bd.Vector(x, y, z + 0.5)), f"air over the step at X {x}"
            assert not body.is_inside(bd.Vector(x, y, z - 0.5)), f"the step at X {x} is solid"
    x = bg.walls(188.0)[0] - grow + 0.25                # front wall, on the centre line
    z = bg.step_z(x) + lift
    assert body.is_inside(bd.Vector(x, 0, z + 0.5)), "air over the front wall's step"
    assert not body.is_inside(bd.Vector(x, 0, z - 0.5)), "the front wall's step is solid"


def check_crest(body, grow=0.0):
    """Asserts that the top of `body` follows the rim crest: air just under it, none just over it,
    from the front lip to the rear, and that the rear reaches back over the ledge to its step."""
    for x in (-120.0, -60.0, 0.0, 60.0, 120.0, 130.0):
        z = bg.crest_z(x)
        assert body.is_inside(bd.Vector(x, 0, z - 0.3)), f"air under the crest at X {x}"
        assert not body.is_inside(bd.Vector(x, 0, z + 0.3)), f"nothing over the crest at X {x}"
    x = bg.LEDGE_X - 1.0 + grow
    assert body.is_inside(bd.Vector(x, 0, bg.LEDGE_Z + 1.0)), "air over the rear ledge"
    assert not body.is_inside(bd.Vector(x, 0, bg.RIM_Z + 0.2)), "the ledge itself is solid"


@model
def bin_cavity():
    """The air volume of the bin, from the felt floor up to the rim crest: the largest solid that
    touches every wall, less the slotted strips along the side walls' rear half (their slots stay
    open). Above RIM_Z (192.5) it rises straight up to the crest, inside the outward curl of the
    bead."""
    body = cavity_solid() - bg.slot_strips()
    length, w_front, w_rear = opening_size(THROAT)
    # Throat (Creality scan): 246.7 long; 192.3 / 185.4 wide at 70 mm either side of mid-length,
    # 194.9 / 182.8 at the corners of the section.
    assert abs(length - 246.7) < 0.3 and abs(w_front - 194.9) < 0.3 and abs(w_rear - 182.8) < 0.3, \
        (length, w_front, w_rear)
    bb = body.bounding_box()
    assert abs(bb.min.Z) < 1e-6 and abs(bb.max.Z - bg.crest_z(bb.max.X)) < 0.05, bb
    assert abs(bb.max.X - bg.LEDGE_X) < 0.05, bb
    check_crest(body)
    check_step(body)
    check_strips(body)
    body.label = "bin_cavity"
    body.color = CAVITY_COLOR
    return body


@model
def bin_shell():
    """The bin walls up to the rim crest, the slotted strips (tabs and slots whole) and a deck
    whose top follows the crest, for interference checks with a design.

    Wall thickness and the deck are not measured; only the inner surfaces are. Above RIM_Z the
    walls stand straight up to the crest, where the real bead curls outward.
    """
    inner = cavity_body(z_top=bg.CREST_TOP_Z + 10.0, fillet=False)
    outer = cavity_body(grow=SHELL_WALL, z_top=bg.CREST_TOP_Z + 10.0, fillet=False)
    floor = bd.extrude(section_face(SECTIONS[0], grow=SHELL_WALL), amount=SHELL_WALL, dir=(0, 0, -1))
    walls = ((outer + floor) - inner) & bg.under_crest()
    strips = bg.slot_strips() & outer & bg.under_crest()
    x0 = min(p[0] for p in section_points(SECTIONS[-1])) - DECK_MARGIN   # front lip
    x1 = bg.LEDGE_X + DECK_MARGIN                                          # rear step
    deck_face = bd.Pos((x0 + x1) / 2, 0, 150) * bd.RectangleRounded(x1 - x0, 200 + 2 * DECK_MARGIN, 15)
    deck = ((bd.extrude(deck_face, amount=bg.CREST_TOP_Z, dir=(0, 0, 1))
             & bg.under_crest() - bg.under_crest(drop=SHELL_WALL)) - inner)
    body = walls + strips + deck
    body.label = "bin_shell"
    body.color = SHELL_COLOR
    return body


@model
def max_insert_envelope():
    """The cavity shrunk by `fit_clearance` on every wall and lifted off the floor by it, the
    slotted strips grown by it: the largest drop-in insert that still slides in. Its top is the
    rim crest, like the cavity's."""
    body = (cavity_solid(grow=-FIT_CLEARANCE, floor_z=FIT_CLEARANCE)
            - bg.slot_strips(grow=-FIT_CLEARANCE))
    check_strips(body, grow=-FIT_CLEARANCE)
    check_crest(body, grow=-FIT_CLEARANCE)
    check_step(body, grow=-FIT_CLEARANCE)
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
