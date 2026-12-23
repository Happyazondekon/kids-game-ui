import math
from bubble_studio import lathe,mat_plastic,mat_wood,torus,uv_sphere,tube
VIEW='icon'
def hat(z=0,s=1.0):
    w=mat_plastic('hat','#FFFFFF',rough=.5,coat=.3);o=[lathe('band',[(0,z),(.56*s,z),(.6*s,z+.04*s),(.63*s,z+.42*s),(.5*s,z+.5*s),(0,z+.5*s)],mat=w)]
    for i in range(7):
        a=math.tau*i/7-math.pi/2;o.append(uv_sphere('puff',.37*s,loc=(.44*s*math.cos(a),.44*s*math.sin(a),z+.68*s),mat=w))
    o.append(uv_sphere('top',.55*s,loc=(0,0,z+.8*s),scale=(1,1,.82),mat=w));return o
def build():
    red=mat_plastic('red','#F0463F');rim=mat_plastic('rim','#FFF1DC');dark=mat_plastic('dark','#2A1B2E',rough=.15,coat=1,grain=0);white=mat_plastic('white','#FFFFFF');pink=mat_plastic('pink','#FF9C8F',rough=.7,coat=0);wood=mat_wood('wood')
    o=[lathe('pot',[(0,-.95),(.6,-.95),(.7,-.935),(.79,-.89),(.86,-.82),(.91,-.73),(.95,-.61),(.975,-.46),(.99,-.28),(1,0),(.98,.32),(0,.32)],mat=red),
       torus('rim',.98,.085,loc=(0,0,.34),mat=rim),
       lathe('lid',[(0,.36),(.93,.36),(.9,.45),(.7,.58),(.4,.66),(0,.68)],mat=red)]
    for s in(-1,1):o.append(torus('handle',.2,.085,loc=(s*1.06,0,.06),rot=(math.radians(90),0,0),mat=rim))
    def on(az,z,r=1.0):a=math.radians(az-90);return(r*math.cos(a),r*math.sin(a),z)
    for s in(-1,1):
        e=uv_sphere('eye',.15,loc=on(s*21,-.1,.96),scale=(.85,.5,1.15),mat=dark);e.rotation_euler[2]=math.radians(s*21);o.append(e)
        o.append(uv_sphere('glint',.045,loc=on(s*21-3,-.02,1.055),mat=white));
        c=uv_sphere('cheek',.12,loc=on(s*39,-.33,.965),scale=(1.1,.35,.75),mat=pink);c.rotation_euler[2]=math.radians(s*39);o.append(c)
    o+=tube('smile',[on(t*13/8,-.3-.12*(1-(t/8)**2),1.0) for t in range(-8,9)],.032,dark)
    o+=hat(.6,1.05)
    # wooden spoon held in the right handle
    sp=tube('spoon',[(1.1,-.12,-.55),(1.3,-.12,.75)],.055,wood)
    b=uv_sphere('bowl',.25,loc=(1.34,-.12,.98),scale=(.82,.4,1.15),mat=wood);b.rotation_euler[1]=math.radians(9)
    return o+sp+[b]
