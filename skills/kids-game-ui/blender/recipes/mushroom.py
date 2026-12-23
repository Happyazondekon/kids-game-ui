import math
from bubble_studio import lathe,mat_plastic,uv_sphere
def build():
    cream=mat_plastic('cream','#FFF1DC',rough=.5);red=mat_plastic('red','#EF4444');white=mat_plastic('white','#FFFFFF')
    o=[lathe('stem',[(0,-.8),(.34,-.8),(.4,-.6),(.28,-.1),(.3,.1),(0,.1)],mat=cream),
       lathe('cap',[(0,.02),(.62,.02),(.86,.12),(.88,.25),(.74,.6),(.42,.84),(0,.93)],mat=red)]
    for az,el,s in((-90,38,.17),(-25,28,.13),(-150,25,.14),(-60,72,.12),(40,40,.14),(150,45,.14)):
        a,e=math.radians(az),math.radians(el);o.append(uv_sphere('dot',s,loc=(.84*math.cos(e)*math.cos(a),.84*math.cos(e)*math.sin(a),.12+.8*math.sin(e)),scale=(1,1,.75),mat=white))
    return o
