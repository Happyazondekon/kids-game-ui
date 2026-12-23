import math
from bubble_studio import lathe,mat_plastic,uv_sphere,torus
def build():
    cup=mat_plastic('cup','#8B5CF6');ice=mat_plastic('icing','#FF9CC4',rough=.45);red=mat_plastic('red','#EF4035')
    o=[lathe('cup',[(0,-.9),(.52,-.9),(.6,-.84),(.8,-.1),(.76,-.04),(0,-.04)],mat=cup)]
    for i in range(18):
        a=math.tau*i/18;r=uv_sphere('rib',.07,loc=(.685*math.cos(a),.685*math.sin(a),-.47),scale=(1,1,5.6),mat=cup,seg=24);r.rotation_euler=(0,math.radians(15),a);o.append(r)
    for R,r,z in((.58,.28,.06),(.4,.26,.36),(.2,.22,.62)):o.append(torus('swirl',R,r,loc=(0,0,z),mat=ice))
    return o+[uv_sphere('fill',.5,loc=(0,0,.2),mat=ice),uv_sphere('cherry',.2,loc=(0,0,.95),mat=red)]
