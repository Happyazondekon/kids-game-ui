import math
from bubble_studio import lathe,mat_plastic,mat_food,uv_sphere,torus
def build():
    b=mat_plastic('bowl','#2F8FF0');s=mat_plastic('soup','#FF5A2A',rough=.3);g=mat_plastic('green','#35B957');w=mat_plastic('cream','#FFF6E6')
    o=[lathe('bowl',[(0,-.6),(.42,-.6),(.46,-.48),(.75,-.25),(.96,.1),(1.02,.34),(.94,.34),(.9,.2),(0,.2)],mat=b),torus('lip',.98,.055,loc=(0,0,.34),mat=w),lathe('soup',[(0,.27),(.93,.27),(.93,.2),(0,.2)],mat=s)]
    for a in(0,120,240):
        t=math.radians(a+20);l=uv_sphere('basil',.24,loc=(.2*math.cos(t),.2*math.sin(t),.34),scale=(1.15,.6,.3),mat=g);l.rotation_euler[2]=t;o.append(l)
    for x,y in((-.55,-.25),(.5,-.4),(.05,-.65),(.55,.3),(-.4,.45)):o.append(uv_sphere('cream',.08,loc=(x,y,.28),scale=(1,1,.4),mat=w))
    return o
