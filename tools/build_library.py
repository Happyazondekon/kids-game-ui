"""Rebuild assets/ and catalog.json from a source folder (HeyHappy Studio internal use)."""
import json,os,sys,shutil
from PIL import Image
SRC=sys.argv[1]; OUT=os.path.join(os.path.dirname(__file__),'../skills/kids-game-ui/assets')
C=lambda pre,cols,tags,**k:{f'{pre}_{c}':(f'{pre}_{c}',tags+' '+c) for c in cols.split()}
ICONS={'gem':'diamond premium currency','coin':'money currency gold','heart':'life lives health','star':'rating score xp points','flame':'streak daily fire','trophy':'win award achievement','lock':'locked level parental','bulb':'hint idea help','stopwatch':'timer time challenge speed','chest':'treasure reward closed loot','chest_open':'treasure reward open loot','gems_s':'diamond pack small shop','gems_m':'diamond pack medium shop','gems_l':'diamond pack large shop','gems_chest':'diamond pack best shop treasure','gift':'present reward bonus','gift_blue':'present daily reward pedestal','gift_purple':'present daily reward pedestal','gift_red':'present daily reward pedestal','rank_bronze':'medal league third','rank_silver':'medal league second','rank_gold':'medal league first','rank_platinum':'medal league','rank_diamond':'medal league','nav_home':'tab house navigation','nav_lessons':'tab book navigation learn read','nav_challenge':'tab sword battle quest navigation','nav_leaderboard':'tab podium ranking navigation','nav_profile':'tab user avatar account navigation',
 'op_plus':'math add sign','op_minus':'math subtract sign','op_times':'math multiply sign','op_divide':'math divide sign','op_equals':'math equal sign',**{f'digit_{i}':f'number math {w}' for i,w in enumerate('zero one two three four five six seven eight nine'.split())},**{f'book_{c}':f'lesson read course {c}' for c in 'blue green orange purple'.split()}}
OBJ={**{f'apple_{c}':f'fruit food count {c}' for c in('red','green')},**{f'balloon_{c}':f'party pop {c}' for c in 'blue pink red yellow'.split()},**{f'candy_{c}':f'sweet food count {c}' for c in 'blue pink red yellow'.split()},**{f'cube_{c}':f'block count {c}' for c in 'blue green orange purple red yellow'.split()},**{f'plate_{c}':f'dish share group {c}' for c in 'lilac mint peach sky'.split()},
 'basket':'container drop zone wicker','jar':'container glass collect','sack':'bag loot container','pizza_top':'food fraction round','cake_top':'food fraction birthday round','choco_tile':'chocolate food fraction square','watermelon':'fruit food','flour_bag':'food weight kitchen','weight':'scale kilogram measure','front_balance_stand':'scale balance part','front_balance_beam':'scale balance part','front_balance_pan':'scale balance part','front_clock_face':'time alarm clock blank dial','front_coin_bronze':'blank money token','front_coin_silver':'blank money token','front_coin_gold':'blank money token','front_pencil':'draw write tool','front_pin_blue':'map marker location','front_pin_orange':'map marker location','pedestal':'podium stand platform','peg_top':'button dot board','house_icon':'home building world'}
OBJ.update({f'shape_{s}':'geometry shape' for s in 'circle hexagon octagon parallelogram pentagon rectangle rhombus square star trapezoid triangle'.split()})
FUR={'armchair':'seat','sofa':'seat couch','bed':'bedroom sleep','bookshelf':'books library','chair':'seat','desk':'computer work','table':'dining','lamp':'light','plant':'cactus pot','rug':'floor carpet','tv':'screen','fridge':'kitchen','sink':'kitchen','stove':'kitchen oven','toybox':'toys blocks','telescope':'space observe','beaker':'science lab chemistry','solar_panel':'science energy','magnifier':'mirror stand','treasure':'reward chest gold'}
MAP={f'node_{c}':f'level button path {c}' for c in 'primary success accent danger purple current locked'.split()}
SCN={'scene_market':'market stall shop background','scene_clock':'shelf desk background','scene_pizza':'picnic tablecloth background','scene_craft':'cutting mat board background','scene_desk':'grid paper background'}
ENV={'env_space':'planet rocket world background','env_garden':'nature hills world background','env_underwater':'sea fish world background','env_planet':'mars world background'}
REN=lambda n:{'pizza_top':'pizza','cake_top':'cake','choco_tile':'chocolate','house_icon':'house','peg_top':'peg','front_clock_face':'clock_blank'}.get(n,n.replace('front_','').replace('env_','world_').replace('coin_','token_') if n!='coin' else n)
def square(im):
    b=im.split()[3].point(lambda v:255 if v>8 else 0).getbbox();im=im.crop(b);k=round(max(im.size)*1.06);q=Image.new('RGBA',(k,k),(0,0,0,0));q.paste(im,((k-im.width)//2,(k-im.height)//2));return q
SYN={'cook':'cooking chef restaurant bake','food':'cooking cook meal eat','kitchen':'cooking cook chef','fruit':'food eat healthy','reward':'complete finish victory success','award':'complete finish victory success','score':'complete level finish','treasure':'pirate','world':'scene theme level','background':'scene','rocket':'astronaut','read':'story reading','math':'number school','school':'learn','grade':'school','game':'play'}
EXTRA={'objects':{'rocket':'space ship launch','bolt':'energy lightning power fast boost','mushroom':'forest nature','carrot':'vegetable food kitchen','tomato':'vegetable food kitchen','tomato_soup':'dish bowl food kitchen','cupcake':'dessert food sweet birthday','pine':'tree forest nature','chef_hat':'cook kitchen food tab','speaker':'sound audio listen volume white'},'characters':{'owl':'bird animal forest night mascot hero reading','owl_on_stump':'bird animal forest night mascot hero reading','little_chef':'cook pot kitchen mascot hero food'},'letters':{f'letter_{c}':f'alphabet spelling word abc read {c}' for c in 'abcdefghijklmnopqrstuvwxyz'},'scenes':{'world_forest':'night moon trees nature world background'}}
def find(dirs,n):
    for d in dirs:
        for sub in('3.0x/',''):
            p=f'{SRC}/{d}/{sub}{n}.webp'
            if os.path.exists(p):return p
    print('MISSING',n)
cat=[]
for name,items,dirs in(('icons',ICONS,['icons']),('objects',OBJ,['objects']),('furniture',FUR,['house/shop']),('map',MAP,['map']),('scenes',{**SCN,**ENV},['objects','house/shop','house/env'])):
    d=f'{OUT}/{name}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
    for n,t in items.items():
        p=find(dirs,n)
        if not p:continue
        r=REN(n);im=Image.open(p).convert('RGBA');m=1040 if name=='scenes' else 330
        if max(im.size)>m:im.thumbnail((m,m))
        if name=='scenes':im=im.convert('RGB')
        elif not n.startswith('front_balance'):im=square(im)
        im.save(f'{d}/{r}.webp',quality=88,method=6);cat.append(dict(id=r,category=name,file=f'{name}/{r}.webp',size=list(im.size),tags=sorted(set((r.replace('_',' ')+' '+t).split()))))
EX=os.path.join(os.path.dirname(__file__),'extra')
for name,items in EXTRA.items():
    os.makedirs(f'{OUT}/{name}',exist_ok=True)
    for r,t in items.items():
        shutil.copy(f'{EX}/{r}.webp',f'{OUT}/{name}/{r}.webp');cat.append(dict(id=r,category=name,file=f'{name}/{r}.webp',size=list(Image.open(f'{EX}/{r}.webp').size),tags=sorted(set((r.replace('_',' ')+' '+t).split()))))
for a in cat:a['tags']=sorted(set(a['tags'])|{w for t in a['tags'] for w in SYN.get(t,'').split()})
cat.sort(key=lambda a:['characters','icons','objects','letters','furniture','map','scenes'].index(a['category']))
json.dump(dict(name='HeyHappy kids game UI library',license='CC-BY-4.0',count=len(cat),assets=cat),open(f'{OUT}/catalog.json','w'),indent=1)
print(len(cat),{c:sum(a['category']==c for a in cat) for c in sorted({a['category'] for a in cat})})
