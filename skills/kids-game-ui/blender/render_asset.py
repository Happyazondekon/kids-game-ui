"""Render a new sprite that matches the library.

    python3 blender/render_asset.py blender/recipes/rocket.py --out ./assets
    blender -b -P blender/render_asset.py -- blender/recipes/rocket.py --out ./assets

A recipe is a Python file with build() returning a list of objects, about 2 units tall.
The sprite is cropped and centred in a square. Use --size 800 for a hero character.
Optional: VIEW = 'object' (3/4 view, contact shadow), 'icon' (nearly frontal, no shadow).
Needs `pip install bpy pillow` (Python 3.13) or Blender 4.2+ with pillow.
"""
import argparse,importlib.util,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
from bubble_studio import reset_scene,studio_lights,frame_objects,render_to
from PIL import Image,ImageDraw,ImageFilter

def contact_shadow(im):
    box=im.split()[3].point(lambda v:255 if v>40 else 0).getbbox()
    if not box:return im
    x0,_,x1,y1=box;w=x1-x0;cx=(x0+x1)/2;ew,eh=w*.42,max(6,w*.075)
    sh=Image.new('L',im.size,0);ImageDraw.Draw(sh).ellipse((cx-ew,y1-eh*1.1,cx+ew,y1+eh*.9),fill=90)
    sh=sh.filter(ImageFilter.GaussianBlur(max(4,w*.045)));base=Image.new('RGBA',im.size,(20,30,60,0));base.putalpha(sh)
    return Image.alpha_composite(base,im)

def main():
    argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
    ap=argparse.ArgumentParser();ap.add_argument('recipe');ap.add_argument('--out',default='.');ap.add_argument('--size',type=int,default=330);ap.add_argument('--samples',type=int,default=64)
    ap.add_argument('--name');ap.add_argument('--set',nargs='*',default=[],metavar='VAR=VALUE')
    a=ap.parse_args(argv);name=a.name or os.path.splitext(os.path.basename(a.recipe))[0]
    spec=importlib.util.spec_from_file_location(name,a.recipe);r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
    for kv in a.set:k,_,v=kv.partition('=');setattr(r,k,v)
    view=getattr(r,'VIEW','object');reset_scene();objs=r.build();bpy.context.view_layer.update();studio_lights(1.0)
    if view=='icon':frame_objects(objs,elevation_deg=12,azimuth_deg=-10,padding=1.1)
    else:frame_objects(objs,elevation_deg=22,azimuth_deg=-28,padding=1.25)
    out=os.path.abspath(a.out);os.makedirs(out,exist_ok=True);png=os.path.join(out,name+'.tmp.png')
    render_to(png,round(a.size*1.3),round(a.size*1.3),samples=a.samples);im=Image.open(png).convert('RGBA')
    if view!='icon':im=contact_shadow(im)
    box=im.split()[3].point(lambda v:255 if v>8 else 0).getbbox()
    if box:  # crop, then centre in a square so every sprite fills its slot the same way
        im=im.crop(box);side=round(max(im.size)*1.06);sq=Image.new('RGBA',(side,side),(0,0,0,0));sq.paste(im,((side-im.width)//2,(side-im.height)//2));im=sq.resize((a.size,a.size),Image.LANCZOS)
    im.save(os.path.join(out,name+'.webp'),quality=90,method=6);os.remove(png);print('saved',os.path.join(out,name+'.webp'))
main()
