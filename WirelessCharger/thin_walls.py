"""Thin every wall of WirelessChargerOrganizer_wall1.2mm.printed-backup.stl further, keeping the outside as it is.

There is no source CAD for this part, only the mesh, so the walls are thinned by a mesh boolean:
the outer faces are fitted as planes, each pocket gets a cutter whose sides lie WALL inside them,
and the cutters are subtracted from the source. Outside faces, rounded edges, and the floor (2.5 mm,
flat underside) are untouched. The original (thicker) mesh is gone, so this can
only remove material: WALL must be below the source's 1.2 mm.

  - side walls (both vertical), rear wall: WALL, measured square to the face
  - front wall (leans out 17.5 deg): WALL square to its outer face
  - behind the cable recess in the front wall: WALL, and WALL above the recess roof
  - both dividers: WALL, centred where the dividers are

Usage: python thin_walls.py [--wall 1.0]  -> WirelessChargerOrganizer_wall<w>mm.stl beside this script
"""
import argparse
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
SRC = HERE / "WirelessChargerOrganizer_wall1.2mm.printed-backup.stl"   # the geometry the planes below were fitted to
SRC_WALL = 1.2         # wall thickness of SRC; cutters can only thin below it
FLOOR_Z = 2.5          # pocket floors; cutters start here
CROSS_DIV_Y = 46.44    # centre of the cross divider
LONG_DIV_X = 35.57     # centre of the lengthwise divider
RECESS_X = (19.0, 32.0)
RECESS_TOP_Z = 20.27


def fit_plane(m, sel):
    """Plane through the vertices of the selected faces, as (outward unit normal n, d): n.p = d."""
    p = m.triangles[sel].reshape(-1, 3)
    c = p.mean(axis=0)
    n = np.linalg.svd(p - c)[2][2]
    if n @ m.face_normals[sel].mean(axis=0) < 0:
        n = -n
    return n, float(n @ c)


def halfspaces_to_manifold(planes):
    """Convex solid {p : n.p <= d for every (n, d)}, cut from a box enclosing the part."""
    s = mf.Manifold.cube([300, 300, 300], center=True).translate([34, 63, 40])
    for n, d in planes:
        s = s.trim_by_plane(list(-np.asarray(n, float)), -d)  # keeps (-n).p >= -d, i.e. n.p <= d
    return s


def to_manifold(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                               tri_verts=np.asarray(m.faces, np.uint32)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wall", type=float, default=1.0)
    w = ap.parse_args().wall
    if not 0 < w < SRC_WALL:
        ap.error(f"--wall must be between 0 and {SRC_WALL:g} mm (the source's walls); got {w:g}")
    m = trimesh.load(SRC)
    n, c = m.face_normals, m.triangles_center

    # outer faces of the part, as fitted planes (outward normals)
    px = fit_plane(m, (n[:, 0] > 0.99) & (c[:, 0] > 67.9))                 # +X, x = 68
    mx = fit_plane(m, (n[:, 0] < -0.999) & (np.abs(c[:, 0] - 3) < 0.01))   # -X, x = 3
    rear = fit_plane(m, (n[:, 1] > 0.99) & (c[:, 1] > 126))                # +Y, y = 126.13
    rx = (c[:, 0] > RECESS_X[0] + 0.1) & (c[:, 0] < RECESS_X[1] - 0.1)
    front = fit_plane(m, (np.abs(n[:, 0]) < 0.01) & (n[:, 1] < -0.94) & (n[:, 2] < -0.3) & (n[:, 2] > -0.33) & (c[:, 1] < 9) & ~rx)
    recess = fit_plane(m, (n[:, 1] < -0.9) & (n[:, 2] < -0.2) & (c[:, 1] < 11) & rx & (c[:, 2] < RECESS_TOP_Z))
    for name, (nn, d) in dict(px=px, mx=mx, rear=rear, front=front, recess=recess).items():
        print(f"  plane {name:6s} n=({nn[0]:+.4f},{nn[1]:+.4f},{nn[2]:+.4f}) d={d:+.3f}")

    inset = lambda pl: (pl[0], pl[1] - w)              # the plane moved WALL inward
    floor = ((0, 0, -1), -FLOOR_Z)                      # z >= floor
    ex, ey = np.eye(3)[0], np.eye(3)[1]

    front_b = [floor, inset(px), inset(front), (ey, CROSS_DIV_Y - w / 2)]
    left_b = [floor, (ey * -1, -(CROSS_DIV_Y + w / 2)), inset(rear), (ex, LONG_DIV_X - w / 2)]
    right_b = [floor, (ey * -1, -(CROSS_DIV_Y + w / 2)), inset(rear), (ex * -1, -(LONG_DIV_X + w / 2)), inset(px)]

    front_cut = halfspaces_to_manifold(front_b + [inset(mx)])
    # keep WALL behind the cable recess and WALL above its roof
    keep = halfspaces_to_manifold([((-1, 0, 0), -(RECESS_X[0] - w)), ((1, 0, 0), RECESS_X[1] + w),
                                   ((0, 0, 1), RECESS_TOP_Z + w), ((-recess[0]), -(recess[1] - w))])
    front_cut = front_cut - keep
    cut = front_cut + halfspaces_to_manifold(left_b + [inset(mx)]) + halfspaces_to_manifold(right_b)

    out = to_manifold(m) - cut
    g = out.to_mesh()
    res = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)
    dst = HERE / f"WirelessChargerOrganizer_wall{w:g}mm.stl"
    res.export(dst)
    print(f"wrote {dst.name}: {len(res.faces)} faces, watertight {res.is_watertight}, "
          f"volume {m.volume:.0f} -> {res.volume:.0f} mm3, bounds {res.bounds.round(2).tolist()}")


if __name__ == "__main__":
    main()
