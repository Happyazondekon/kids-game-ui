"""'Hear it' icon: speaker and two sound waves."""
import math
from bubble_studio import sharp_poly_shape, mat_plastic
VIEW = 'icon'
def arc(r, w, a=46, n=14):
    out = [(r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in [-a + 2 * a * i / n for i in range(n + 1)]]
    inn = [((r - w) * math.cos(math.radians(t)), (r - w) * math.sin(math.radians(t))) for t in [a - 2 * a * i / n for i in range(n + 1)]]
    return [(x - .12, y) for x, y in out + inn]
def build():
    m = mat_plastic('white', '#FFFFFF', rough=.3, grain=0)
    return [sharp_poly_shape('cone', [(-.9, .24), (-.55, .24), (-.12, .6), (-.12, -.6), (-.55, -.24), (-.9, -.24)], depth=.1, bevel=.1, mat=m)] + \
           [sharp_poly_shape('wave', arc(r, .07), depth=.06, bevel=.07, mat=m) for r in (.52, .92)]
