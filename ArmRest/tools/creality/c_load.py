"""Shared loader for the Creality scan (PLY is the compact binary copy)."""
import os, numpy as np, trimesh
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLY = os.path.join(ROOT, "OriginalScan/B3D LABS/B3D LABS/Mesh_20261205190306/Mesh_20261205190306.ply")
# Outputs (.npz, .npy, .png, crops) are scratch: they go to the git-ignored tmp/creality/.
OUT = os.path.join(ROOT, "tmp/creality/")
os.makedirs(OUT, exist_ok=True)

def load(main_only=True):
    m = trimesh.load(PLY, process=False)
    m = trimesh.Trimesh(m.vertices, m.faces, process=True)
    if main_only:
        cc = m.split(only_watertight=False)
        m = max(cc, key=lambda c: len(c.faces))
    return m
