"""The three organizer designs seated in the scanned bin, for viewing their fit.

Not a design: each model puts one design's assembly at its modelled height (its underside
`Z_BASE` above the felt) in the reference `bin_shell`, cut along the car's centre line so that
the fit shows: the seat pads on the end walls and, on the remaining (driver's, +Y) side wall,
the slotted strips beside the strip relief. `designs_in_bin` sets the three bins side by side
along +Y, c1 to c3. The shell is drawn light, so the dark parts stand out.

Frame: the bin's (`sorento_armrest_bin_cavity.py`): Z = 0 on the felt, XY on the throat's
centre, -X the front of the car. c2 is shown closed.
"""

import sys
from pathlib import Path

import build123d as bd
from cad import model

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

SHELL_COLOR = "#C9CED6"
SPACING = 300.0         # between the bins' centre lines in designs_in_bin
DESIGNS = {             # folder, module, assembly model
    "c1": ("concept_1_drop_in_tray", "sorento_armrest_organizer", "sorento_organizer_assembly"),
    "c2": ("concept_2_cantilever", "sorento_cantilever_organizer", "cantilever_assembly_closed"),
    "c3": ("concept_3_bento", "sorento_bento_caddy_organizer", "bento_assembly"),
    "c4": ("concept_4_two_layer", "sorento_two_layer_organizer", "two_layer_assembly"),
}


def half_shell():
    """The bin's walls, strips and deck on the +Y side of the centre line."""
    import sorento_armrest_bin_cavity as cav
    shell = cav.bin_shell().shape & (bd.Pos(0, 200, 100) * bd.Box(600, 400, 400))
    shell.label, shell.color = "bin_shell_half", SHELL_COLOR
    return shell


def seated(name):
    """One design's assembly at its modelled height in the half shell."""
    folder, module, assembly = DESIGNS[name]
    sys.path.insert(0, str(HERE.parent / folder))
    m = __import__(module)
    parts = []
    for child in getattr(m, assembly)().shape.children:
        part = bd.Pos(0, 0, m.Z_BASE) * child
        part.label, part.color = child.label, child.color
        parts.append(part)
    return bd.Compound(children=[half_shell(), *parts], label=f"{name}_in_bin")


@model
def c1_in_bin():
    return seated("c1")


@model
def c2_in_bin():
    return seated("c2")


@model
def c3_in_bin():
    return seated("c3")


@model
def c4_in_bin():
    return seated("c4")


@model
def designs_in_bin():
    rows = []
    for k, make in enumerate((c1_in_bin, c2_in_bin, c3_in_bin)):
        row = make().shape
        placed = bd.Pos(0, k * SPACING, 0) * row
        placed.label = row.label
        rows.append(placed)
    return bd.Compound(children=rows, label="designs_in_bin")


if __name__ == "__main__":
    c1_in_bin()
    c2_in_bin()
    c3_in_bin()
    c4_in_bin()
    designs_in_bin()
