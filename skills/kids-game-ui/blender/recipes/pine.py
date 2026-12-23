"""Chunky night pine."""
from bubble_studio import lathe, mat_plastic
def build():
    leaf = mat_plastic('leaf', '#1F7F78', rough=.5, coat=.3); bark = mat_plastic('bark', '#6B4636', rough=.6, coat=.2)
    o = [lathe('trunk', [(0, -1.1), (.17, -1.1), (.19, -1.04), (.15, -.6), (0, -.6)], mat=bark)]
    for z, r, h in ((-.72, .72, .8), (-.2, .57, .72), (.28, .41, .68)):
        o.append(lathe('tier', [(0, z + .04), (r * .8, z), (r * .97, z + .03), (r, z + .1), (r * .9, z + .2), (r * .45, z + h * .68), (r * .16, z + h * .95), (0, z + h)], mat=leaf))
    return o
