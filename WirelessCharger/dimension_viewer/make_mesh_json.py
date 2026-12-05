"""Writes mesh.json for the dimension viewer (index.html) and prints the ray-cast measurements it shows.

Usage: python make_mesh_json.py   (reads ../WirelessChargerOrganizer_wall1.2mm.stl, the printed backup and
modify_organizer.py's settings; writes mesh.json beside this script)

mesh.json holds, base64-encoded: vertices quantized to 0.01 mm (int16), triangle indices (uint16), a
wall-group id per triangle (uint8, for the table's highlights) and a change id per triangle (uint8:
1 tilted strip, 2 added width, 3 added length, 4 lowered tops). "ghost" is the printed part, drawn as
an outline. For colouring only, the mesh is split along the edges of the added bands.
"""
import base64, json, sys
from pathlib import Path

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import modify_organizer as MO  # noqa: E402

m = trimesh.load(MO.OUT)
ghost = trimesh.load(MO.PRINTED)

# split along the band edges so each band can take its own colour
X0, X1 = MO.LEFT_AT - MO.LEFT, MO.LEFT_AT                  # added width, x 7 .. 10
Y0, Y1 = MO.LONG_AT, MO.LONG_AT + MO.LONG                  # added length, y 124.5 .. 131.5
for axis, at in [(0, X0), (0, X1), (1, Y0), (1, Y1)]:
    m = MO.cut(m, axis, at)
    m = trimesh.Trimesh(m.vertices, m.faces)
    m.merge_vertices(digits_vertex=5)
m.update_faces(m.nondegenerate_faces())
m.remove_unreferenced_vertices()
assert m.is_watertight

n, c = m.face_normals, m.triangles_center
ax, ay, az = np.abs(n).T

g = np.zeros(len(m.faces), np.uint8)
g[(ax > 0.9) & (c[:, 0] > 64.9)] = 1                              # +X wall
g[(ax > 0.9) & (c[:, 0] < 2.6)] = 2                               # -X wall and its tilted strip
g[(ay > 0.98) & (c[:, 1] > Y1 - 1)] = 3                           # rear wall
g[(ay > 0.9) & (az > 0.2) & (c[:, 1] < 11)] = 4                   # front wall
g[(ay > 0.98) & (c[:, 1] > 45.4) & (c[:, 1] < 47.5)] = 5          # cross divider
g[(ax > 0.98) & (c[:, 0] > 34.5) & (c[:, 0] < 36.6) & (c[:, 1] > 46.5) & (c[:, 1] < Y1 + 0.7)] = 6  # lengthwise divider
g[(az > 0.99) & ((c[:, 2] < 0.01) | (np.abs(c[:, 2] - 2.5) < 0.01))] = 7   # floor
# cable recess and the stepped wall behind it (x > 10, so where it was)
notch = (c[:, 0] > 18.9) & (c[:, 0] < 32.1) & (c[:, 1] < 10.5) & (c[:, 2] < 20.4)
g[notch & (((ax > 0.98) & ((np.abs(c[:, 0] - 19) < 0.05) | (np.abs(c[:, 0] - 32) < 0.05)))
           | ((az > 0.99) & (np.abs(c[:, 2] - 20.27) < 0.05)) | ((ay > 0.9) & (az > 0.2) & (c[:, 1] > 3)))] = 8
bump = (c[:, 0] > 17.2) & (c[:, 0] < 33.8) & (c[:, 1] < 12) & (c[:, 2] > 2.5) & (c[:, 2] < 22)
side = (ax > 0.98) & (((c[:, 0] > 17.25) & (c[:, 0] < 18.05)) | ((c[:, 0] > 32.95) & (c[:, 0] < 33.75)))
roof = (az > 0.99) & (c[:, 2] > 21.2) & (c[:, 2] < 22)
g[bump & (side | roof | ((ay > 0.9) & (az > 0.2) & (c[:, 0] > 17.3) & (c[:, 0] < 33.7) & (c[:, 1] > 6)))] = 8

# changes; later rules win
ch = np.zeros(len(m.faces), np.uint8)
ch[(c[:, 2] > MO.LOW_FROM) & (n[:, 2] > 0.25)] = 4                # tops, lowered (scaled above z 26)
vertical = MO.build(MO.PRINTED)                                   # the same part without the tilt
_, d, _ = trimesh.proximity.closest_point(vertical, c)
ch[d > 0.02] = 1                                                  # tilted strip
ch[(c[:, 0] > X0) & (c[:, 0] < X1)] = 2                           # added width
ch[(c[:, 1] > Y0) & (c[:, 1] < Y1)] = 3                           # added length
print("groups", np.bincount(g, minlength=9).tolist(), "changes", np.bincount(ch, minlength=5).tolist())


def pack(mesh):
    q = np.round(mesh.vertices * 100).astype(np.int16)
    assert np.abs(q / 100 - mesh.vertices).max() < 0.006 and len(q) < 65536
    b = lambda a: base64.b64encode(a.tobytes()).decode()
    return {"pos": b(q), "idx": b(mesh.faces.astype(np.uint16)), "nv": len(q), "nf": len(mesh.faces)}


d = {"scale": 0.01, **pack(m), "grp": base64.b64encode(g.tobytes()).decode(),
     "chg": base64.b64encode(ch.tobytes()).decode(), "ghost": pack(ghost)}
out = HERE / "mesh.json"
out.write_text(json.dumps(d))
print("faces", len(m.faces), "ghost faces", len(ghost.faces), "bytes", out.stat().st_size)

# the measurements behind the viewer's table
def hits(o, v):
    o, v = np.array([o], float), np.array([v], float) / np.linalg.norm(v)
    loc, _, _ = m.ray.intersects_location(o, v)
    return np.sort((loc - o) @ v[0]).round(3)
print("bounds", m.bounds.round(3).tolist(), "volume", round(m.volume / 1000, 2), "cm3")
for x, y in [(50, 0.5), (20, 46.4), (35.6, 90), (50, 132.5), (67.4, 10), (67.4, 40), (67.4, 60), (67.4, 120), (67.4, 128)]:
    print(f"top z at ({x}, {y})", round(200 - hits((x, y, 200), (0, 0, -1))[0], 2))
for y, z in [(28, 3), (28, 20), (90, 3), (90, 40)]:
    print(f"x-ray y{y} z{z}", (hits((-20, y, z), (1, 0, 0)) - 20).round(2).tolist())
for x, z in [(20, 3), (40, 3), (50, 30)]:
    print(f"y-ray x{x} z{z}", (hits((x, -20, z), (0, 1, 0)) - 20).round(2).tolist())
print("floor at (50, 90)", (80 - hits((50, 90, 80), (0, 0, -1))).round(2).tolist())
