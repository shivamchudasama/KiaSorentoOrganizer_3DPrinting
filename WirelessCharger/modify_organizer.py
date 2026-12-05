"""Build WirelessChargerOrganizer_wall1.2mm.stl: the tilted -X wall back, wider, longer and lower.

There is no source CAD, only meshes. The steps, from the two backups:

  1. Tilted -X wall back. Start from the tilted backup, whose top strip of the -X wall folds out
     about 6 deg to fill the wider gap on that side of the bin. Its walls are already 1.2 mm; only
     its floor lettering (0.5 mm deep) is filled here, as it was in the printed part.
  2. Left side +LEFT mm. Every vertex at x < LEFT_AT moves -LEFT: the -X wall and its tilted strip
     move out, the +X side stays at x = 68. Every face crossing x = LEFT_AT lies parallel to X
     (floor, front wall, cross divider, rear wall), so it stretches in its own plane: exact.
  3. Length +LONG mm. The same at y = LONG_AT, just in front of the rear wall, where the side-wall
     tops are already level: the rear pockets grow and the rear wall moves back.
  4. Height -LOW mm. The mesh is cut at z = LOW_FROM (just above the front wall's top) and
     everything above is scaled in Z so the top comes down by LOW. The front wall and cable recess
     are untouched; the side-wall tops keep their shape, a little flatter, and the tilted strip
     keeps its reach. A plain slab cannot be taken out: the tops slope at every height above the
     front wall, and the front wall leans at every height below it.

Usage: python modify_organizer.py   -> WirelessChargerOrganizer_wall1.2mm.stl beside this script
"""
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
PRINTED = HERE / "WirelessChargerOrganizer_wall1.2mm.printed-backup.stl"   # printed, vertical -X wall
TILTED = HERE / "WirelessChargerOrganizer_wall1.2mm.tilted-backup.stl"
OUT = HERE / "WirelessChargerOrganizer_wall1.2mm.stl"

LETTERING = ((10.0, 19.0), (68.0, 118.0))   # x, y box around the 0.5 mm deep floor lettering
LEFT, LEFT_AT = 3.0, 10.0
LONG, LONG_AT = 7.0, 124.5
LOW, LOW_FROM = 5.0, 26.0
TOP = 68.0                                  # printed part's height
SQUASH = (TOP - LOW - LOW_FROM) / (TOP - LOW_FROM)


def fill_lettering(m):
    s = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                            tri_verts=np.asarray(m.faces, np.uint32)))
    (x0, x1), (y0, y1) = LETTERING
    box = mf.Manifold.cube([x1 - x0, y1 - y0, 2.0]).translate([x0, y0, -1.0])   # z -1 .. 1, inside the 2.5 floor
    g = (s + box).trim_by_plane([0, 0, 1], 0.0).to_mesh()
    return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts))


def stretch(m, axis, at, by):
    """Move every vertex beyond {axis = at} by `by`; refused if a face crossing the plane is not parallel to the axis.

    Slivers under 0.001 mm2 are not checked: their normals are float noise (the printed mesh has a few).
    """
    v = m.triangles[:, :, axis]
    cross = (v.min(1) < at) & (v.max(1) > at) & (m.area_faces > 1e-3)
    off = np.abs(m.face_normals[cross][:, axis]).max(initial=0)
    assert off < 1e-3, f"a face crossing {'xyz'[axis]} = {at} is not parallel to the axis (|n| {off:.4f})"
    p = m.vertices.copy()
    p[p[:, axis] > at, axis] += by
    return trimesh.Trimesh(p, m.faces)


def cut(m, axis, at):
    """The same surface with every face that crosses {axis = at} split there."""
    n = np.eye(3)[axis]
    parts = [m.slice_plane(at * n, s * n, cap=False) for s in (1, -1)]
    return trimesh.util.concatenate(parts)  # merged in Trimesh() below


def build(src=TILTED):
    """The new part from src (the tilted backup; the viewer also builds it from PRINTED, to find the tilt)."""
    m = fill_lettering(trimesh.load(src))
    m = stretch(m, 0, LEFT_AT, LEFT)
    m.apply_translation([-LEFT, 0, 0])
    m = stretch(m, 1, LONG_AT, LONG)
    m = cut(m, 2, LOW_FROM)
    p = m.vertices.copy()
    hi = p[:, 2] > LOW_FROM
    p[hi, 2] = LOW_FROM + (p[hi, 2] - LOW_FROM) * SQUASH
    res = trimesh.Trimesh(p, m.faces)            # merges the cut's vertices
    res.merge_vertices(digits_vertex=5)
    res.update_faces(res.nondegenerate_faces())
    res.remove_unreferenced_vertices()
    return res


def main():
    src = trimesh.load(PRINTED)
    res = build()
    assert res.is_watertight and res.is_volume, "result is not a closed solid"
    assert len(res.split(only_watertight=False)) == 1, "result is more than one body"
    res.export(OUT)
    print(f"wrote {OUT.name}: {len(res.faces)} faces, one closed body, "
          f"volume {src.volume:.0f} -> {res.volume:.0f} mm3")
    print(f"  bounds was {src.bounds.round(2).tolist()}\n  bounds now {res.bounds.round(2).tolist()}")


if __name__ == "__main__":
    main()
