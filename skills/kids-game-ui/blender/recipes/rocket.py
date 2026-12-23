import math
from bubble_studio import lathe,mat_plastic,mat_glass,torus,uv_sphere,rounded_box

def build():
    white=mat_plastic('white','#F7FAFF');red=mat_plastic('red','#EF4444');gold=mat_plastic('gold','#FBBF24');blue=mat_plastic('blue','#1C86F0',rough=.15,coat=1)
    o=[lathe('body',[(0,-.75),(.32,-.75),(.46,-.35),(.5,.05),(.42,.5),(.3,.78)],mat=white),
       lathe('nose',[(.31,.76),(.2,.98),(.08,1.15),(0,1.2)],mat=red),
       lathe('nozzle',[(0,-.95),(.3,-.95),(.24,-.74),(0,-.74)],mat=gold),
       torus('ring',.2,.05,loc=(0,-.47,.18),rot=(math.radians(90),0,0),mat=gold),
       uv_sphere('window',.17,loc=(0,-.45,.18),scale=(1,.4,1),mat=blue)]
    for a in(0,120,240):
        r=math.radians(a-90);f=rounded_box('fin',(.42,.12,.55),.055,red)
        f.location=(.55*math.cos(r),.55*math.sin(r),-.62);f.rotation_euler=(0,math.radians(18),r);o.append(f)
    return o
