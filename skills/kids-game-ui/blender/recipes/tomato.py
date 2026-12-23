import math
from bubble_studio import mat_plastic,uv_sphere,cylinder
def build():
    r=mat_plastic('red','#EF4035');g=mat_plastic('green','#2EA84A');o=[uv_sphere('body',.9,scale=(1,1,.84),mat=r)]
    for i in range(5):
        a=math.tau*i/5+.3;l=uv_sphere('leaf',.3,loc=(.27*math.cos(a),.27*math.sin(a),.75),scale=(1.15,.42,.2),mat=g);l.rotation_euler=(0,math.radians(12),a);o.append(l)
    o.append(cylinder('stem',.07,.3,loc=(0,0,.88),mat=g,bevel=.03));return o
