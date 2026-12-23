"""Mossy stump: the owl's stage."""
import math
from bubble_studio import lathe, mat_plastic, torus, uv_sphere
def build():
    bark = mat_plastic('bark', '#8A5636', rough=.6, coat=.2); wood = mat_plastic('wood', '#F0C68C', rough=.5, coat=.3)
    ring = mat_plastic('ring', '#D39C5E', rough=.5, coat=.3); moss = mat_plastic('moss', '#3FA860', rough=.6, coat=.2)
    o = [lathe('stump', [(0, -.42), (1.08, -.42), (1.12, -.34), (.98, -.05), (.95, .22), (.9, .3), (0, .3)], mat=bark),
         lathe('top', [(0, .325), (.82, .325), (.86, .29)], mat=wood)]
    o += [torus('ring', r, .014, loc=(0, 0, .325), mat=ring) for r in (.22, .42, .62)]
    for a, z, s in ((-150, -.33, .22), (-128, -.37, .17), (-60, -.35, .2), (-38, -.36, .15), (-95, -.39, .13)):
        r = math.radians(a); o.append(uv_sphere('moss', s, loc=(1.04 * math.cos(r), 1.04 * math.sin(r), z), scale=(1.1, 1.1, .6), mat=moss))
    return o
