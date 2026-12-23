import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from little_chef import hat
from bubble_studio import torus,mat_plastic
VIEW='icon'
def build():return hat(0,1.4)+[torus('ribbon',.84,.075,loc=(0,0,.14),mat=mat_plastic('red','#F0463F'))]
