"""Concept 4's lower tray with each of concepts 1-3 above it as the upper layer, put into the
bin as an animation, for viewing.

Not a design: each model holds the reference `bin_shell` cut along the car's centre line (so
its cavity shows), the lower layer (`lower_layer`: `lower_tray`, standing on the felt, top at
bin Z `TRAY_HEIGHT`, and its `folding_handle`, folded rearward) and one design's assembly at its modelled height (its underside `Z_BASE` above
the felt, seated on its pads on the end walls). The designs are unchanged: each already sits
above the lower tray's top. c2 is shown closed.

The animation (`install`, in the exported GLB only; the page and snapshots show the parts
seated): the empty bin; the lower tray appears above it, carried by its handle upright, and
drops onto the felt; the handle folds down over the rear bay; then the upper design appears
and drops onto its pads; held, then the loop restarts.

Frame: the bin's (Z = 0 on the felt, XY on the throat's centre, -X the front of the car).
Models: `install_c1`, `install_c2`, `install_c3`.
"""

import math
import sys
from pathlib import Path

import build123d as bd
from cad import model
from cad.build123d import animation

HERE = Path(__file__).resolve().parent
SRC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(SRC / "reference_bin_cavity"))
import sorento_two_layer_organizer as c4  # noqa: E402

MIN_GAP = 1.0             # least space between the lower tray's top and the upper design
LOWER_COLOR = "#7A828E"   # lighter than the designs, so the two layers read apart
SHELL_COLOR = "#C9CED6"
UPPERS = {                # folder, module, assembly model
    "c1": ("concept_1_drop_in_tray", "sorento_armrest_organizer", "sorento_organizer_assembly"),
    "c2": ("concept_2_cantilever", "sorento_cantilever_organizer", "cantilever_assembly_closed"),
    "c3": ("concept_3_bento", "sorento_bento_caddy_organizer", "bento_assembly"),
}

# the animation (s, and mm of lift over the seated position)
DURATION = 10.0
LOWER_IN, LOWER_DOWN = 1.0, 3.5      # appears, lands
HANDLE_FOLD = (3.6, 4.3)             # the lower tray's handle folds from upright to rearward
UPPER_IN, UPPER_DOWN = 4.5, 7.0
LOWER_LIFT = 230.0                   # its floor above the bin's crest
UPPER_LIFT = 180.0


def half_shell():
    """The bin's walls, strips and deck on the +Y side of the centre line."""
    import sorento_armrest_bin_cavity as cav
    shell = cav.bin_shell().shape & (bd.Pos(0, 200, 100) * bd.Box(600, 400, 400))
    shell.label, shell.color = "bin_shell_half", SHELL_COLOR
    return shell


def drop_in(show, part, appear, land, lift):
    """Hidden until `appear`, then `lift` over its seat, down onto it by `land`."""
    show.channel(part, path="scale", keys=[(0.0, 0.0), (appear, 1.0)], interpolation="STEP")
    show.channel(part, path="translation",
                 keys=[(0.0, (0, 0, lift)), (appear, (0, 0, lift)), (land, (0, 0, 0))])


def fold_handle(show):
    """The lower tray's handle upright (90 deg about its pivot) until it lands, then folded."""
    ax = c4.pivot_axis()
    pivot = ax.position + bd.Vector(0, 0, c4.Z_BASE)
    d, h = ax.direction, math.sin(math.radians(45))
    upright = (d.X * h, d.Y * h, d.Z * h, math.cos(math.radians(45)))   # 90 deg about the pivot
    show.channel("lower_layer/folding_handle", path="rotation", about=tuple(pivot),
                 keys=[(0.0, upright), (HANDLE_FOLD[0], upright), (HANDLE_FOLD[1], (0, 0, 0, 1))])


def install(name):
    folder, module, assembly = UPPERS[name]
    sys.path.insert(0, str(SRC / folder))
    m = __import__(module)
    tray = bd.Pos(0, 0, c4.Z_BASE) * c4.lower_tray().shape
    tray.label, tray.color = "lower_tray", LOWER_COLOR
    handle = bd.Pos(0, 0, c4.Z_BASE) * c4.placed_handle(0.0)
    handle.label, handle.color = "folding_handle", c4.HANDLE_COLOR
    lower = bd.Compound(children=[tray, handle], label="lower_layer")
    parts = []
    for child in getattr(m, assembly)().shape.children:
        part = bd.Pos(0, 0, m.Z_BASE) * child
        part.label, part.color = child.label, child.color
        parts.append(part)
    z_low = min(p.bounding_box().min.Z for p in parts)
    gap = z_low - c4.Z_TOP
    assert gap >= MIN_GAP, f"{name}'s underside (Z {z_low:.1f}) is {gap:.1f} mm over the lower tray's top"
    print(f"install_{name}: lower tray top Z {c4.Z_TOP:.1f}, {name} from Z {z_low:.1f} ({gap:.1f} mm gap)")

    upper = bd.Compound(children=parts, label=f"upper_{name}")
    scene = bd.Compound(children=[half_shell(), lower, upper], label=f"install_{name}")
    show = animation(scene, "install", duration=DURATION)
    drop_in(show, "lower_layer", LOWER_IN, LOWER_DOWN, LOWER_LIFT)
    fold_handle(show)
    drop_in(show, f"upper_{name}", UPPER_IN, UPPER_DOWN, UPPER_LIFT)
    return scene


@model
def install_c1():
    return install("c1")


@model
def install_c2():
    return install("c2")


@model
def install_c3():
    return install("c3")


if __name__ == "__main__":
    install_c1()
    install_c2()
    install_c3()
