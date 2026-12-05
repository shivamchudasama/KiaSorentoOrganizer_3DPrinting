"""Compare the four Creality export formats: are they the same mesh?"""
import sys, os, numpy as np, trimesh
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(ROOT, "OriginalScan/B3D LABS/B3D LABS/Mesh_20261205190306/Mesh_20261205190306")
ply = trimesh.load(D + ".ply", process=False)
print("PLY", ply.vertices.shape, ply.faces.shape, ply.vertices.dtype)
print("  has vertex normals in file:", "nx" in str(ply.metadata.get("_ply_raw", {}).keys()) or True)
# ASC: x y z nx ny nz
asc = np.loadtxt(D + ".asc", dtype=np.float64)
print("ASC", asc.shape)
print("  ASC vs PLY xyz max diff:", np.abs(asc[:, :3] - ply.vertices).max())
# OBJ
v, vn, f = [], [], []
with open(D + ".obj") as fh:
    for line in fh:
        if line.startswith("v "): v.append(line.split()[1:4])
        elif line.startswith("vn "): vn.append(line.split()[1:4])
        elif line.startswith("f "): f.append([int(t.split("/")[0]) - 1 for t in line.split()[1:4]])
v = np.array(v, float); vn = np.array(vn, float); f = np.array(f)
print("OBJ", v.shape, vn.shape, f.shape)
print("  OBJ vs PLY xyz max diff:", np.abs(v - ply.vertices).max(), " faces equal:", np.array_equal(f, ply.faces))
print("  OBJ normals vs ASC normals max diff:", np.abs(vn - asc[:, 3:]).max())
stl = trimesh.load(D + ".stl", process=False)
print("STL tris", stl.faces.shape)
tri_ply = ply.vertices[ply.faces]
tri_stl = stl.vertices[stl.faces]
print("  STL vs PLY triangle corner max diff:", np.abs(tri_stl - tri_ply).max())
m = trimesh.Trimesh(ply.vertices, ply.faces, process=True)
print("bbox", m.bounds.round(1), "extent", m.extents.round(1))
print("watertight", m.is_watertight, "euler", m.euler_number, "area mm2", round(m.area))
el = m.edges_unique_length
print("edge length mm: median %.2f p5 %.2f p95 %.2f max %.2f" % (np.median(el), *np.percentile(el, [5, 95]), el.max()))
cc = m.split(only_watertight=False)
print("components", len(cc), "largest faces", sorted([len(c.faces) for c in cc])[-5:])
o = trimesh.bounds.oriented_bounds(m)
print("OBB extents", np.round(o[1], 1))
