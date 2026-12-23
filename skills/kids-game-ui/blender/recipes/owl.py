"""Night-forest owl: barn-owl heart face, acorn-cap beret, letter satchel. Original character."""
import math
import bpy
from mathutils import Matrix
from bubble_studio import lathe, mat_plastic, uv_sphere, torus, rounded_box

TURN = -17  # degrees: turns the owl towards the library's 3/4 camera


def radius(z):
    """Pear-shaped body: wide hips, slightly narrower head."""
    t = (z + .05) / .92
    r = max(0, 1 - abs(t) ** 2.5) ** (1 / 2.5)
    return r * (.76 - .06 * t)


def build():
    russet = mat_plastic('russet', '#D9693A', rough=.45)
    dark = mat_plastic('wing', '#B14E2A', rough=.45)
    cream = mat_plastic('cream', '#FFF0D6', rough=.5, coat=.35)
    gold = mat_plastic('gold', '#FFBE2E')
    cap = mat_plastic('cap', '#7A4A2C', rough=.5)
    ink = mat_plastic('ink', '#23160F', rough=.12, coat=1, grain=0)
    white = mat_plastic('white', '#FFFFFF', grain=0)
    teal = mat_plastic('teal', '#23A79A')
    o = []

    def ball(r, loc, scale, mat, rot=(0, 0, 0)):
        b = uv_sphere('ball', r, loc=loc, scale=scale, mat=mat)
        b.rotation_euler = [math.radians(a) for a in rot]
        o.append(b)
        return b

    zs = [-.97 + 1.84 * i / 40 for i in range(41)]
    o.append(lathe('body', [(radius(z), z) for z in zs], mat=russet))
    ball(.56, (0, -.40, -.40), (.98, .80, .90), cream)                     # belly
    for x, z in ((-.22, -.24), (0, -.24), (.22, -.24), (-.11, -.41), (.11, -.41), (0, -.58)):
        y = -.40 - .56 * .80 * math.sqrt(max(0, 1 - (x / .549) ** 2 - ((z + .40) / .504) ** 2))
        ball(.055, (x, y, z), (1, .35, .75), russet)                        # chest flecks
    for s in (-1, 1):
        ball(.37, (s * .235, -.52, .27), (1, .5, 1.02), cream, (0, s * 18, s * 14))   # heart face
        ball(.155, (s * .245, -.70, .27), (1, .6, 1.12), ink, (0, 0, s * 14))         # eyes
        ball(.052, (s * .245 - .05, -.80, .345), (1, .5, 1), white)
        ball(.024, (s * .245 + .05, -.79, .20), (1, .5, 1), white)
        ball(.17, (s * .47, -.02, .80), (.62, .5, 1.5), russet, (0, s * 30, 0))       # ear tufts
        ball(.34, (s * .86, -.06, .10), (.42, .62, 1.35), dark, (0, s * 48, 0))       # raised wings
        ball(.2, (s * 1.06, -.09, .10), (.4, .6, 1.3), dark, (0, s * 70, 0))
        ball(.2, (s * .80, -.10, -.12), (.45, .6, 1.3), dark, (0, s * 95, 0))
        for dx in (-.13, 0, .13):
            ball(.1, (s * .27 + dx, -.50, -.86), (.75, 1.5, .8), gold)               # toes
    ball(.1, (0, -.76, .13), (.8, .9, 1.35), gold, (-14, 0, 0))                       # beak
    # acorn-cap beret
    o.append(lathe('cap', [(0, .74), (.44, .72), (.52, .77), (.5, .86), (.36, 1.0), (.16, 1.08), (0, 1.1)], mat=cap))
    o.append(torus('cap_rim', .47, .06, loc=(0, 0, .775), mat=cap))
    ball(.07, (.02, 0, 1.15), (.8, .8, 1.7), cap, (0, 14, 0))
    # satchel for the letters she finds
    bag = rounded_box('bag', (.4, .2, .32), .07, teal)
    bag.location = (.52, -.66, -.56)
    bag.rotation_euler = (0, 0, math.radians(32))
    flap = rounded_box('flap', (.42, .22, .15), .06, teal)
    flap.location = (.52, -.67, -.46)
    flap.rotation_euler = bag.rotation_euler
    o += [bag, flap]
    ball(.045, (.60, -.80, -.51), (1, .6, 1), gold)

    bpy.context.view_layer.update()
    turn = Matrix.Rotation(math.radians(TURN), 4, 'Z')
    for b in o:
        b.matrix_world = turn @ b.matrix_world
    return o
