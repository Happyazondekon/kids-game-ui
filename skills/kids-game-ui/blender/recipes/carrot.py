import math
from bubble_studio import lathe,mat_plastic,uv_sphere
def build():
    c=mat_plastic('orange','#FF8C14');g=mat_plastic('green','#2EB84F')
    o=[lathe('root',[(0,-1),(.09,-.97),(.2,-.65),(.33,-.1),(.4,.3),(.34,.48),(.15,.55),(0,.56)],mat=c)]
    for x,r in((-.2,-24),(0,0),(.2,24)):
        l=uv_sphere('leaf',.3,loc=(x,0,.86),scale=(.42,.42,1.2),mat=g);l.rotation_euler[1]=math.radians(r);o.append(l)
    return o
