"""Hero picture: the owl standing on the mossy stump (one sprite, so the shadow falls on the ground)."""
import importlib.util, os
import bpy
from mathutils import Matrix

def load(name):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.py')
    spec = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def build():
    stump = load('stump').build(); owl = load('owl').build()
    bpy.context.view_layer.update()
    down = Matrix.Translation((0, -.06, -1.13)) @ Matrix.Diagonal((.92, .92, .68, 1))
    for b in stump: b.matrix_world = down @ b.matrix_world
    return owl + stump
