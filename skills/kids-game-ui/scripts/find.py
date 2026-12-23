#!/usr/bin/env python3
"""Search the library and copy what you need into a project. Standard library only.

    python3 scripts/find.py "daily reward"            search (words are ranked, not required)
    python3 scripts/find.py --list icons              list a category
    python3 scripts/find.py --init ./my-screen         copy the CSS and fonts, ready to link
    python3 scripts/find.py --copy gem coin chest --to ./public/ui
"""
import argparse,json,os,shutil,sys
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
cat=json.load(open(os.path.join(A,'catalog.json'),encoding='utf8'))['assets'];byid={a['id']:a for a in cat}
p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('query',nargs='*');p.add_argument('--list',metavar='CATEGORY');p.add_argument('--limit',type=int,default=12)
p.add_argument('--init',metavar='FOLDER');p.add_argument('--copy',nargs='+',metavar='ID');p.add_argument('--to',default='./ui-assets');a=p.parse_args()
if a.init:
    for d in('css','assets/fonts'):os.makedirs(os.path.join(a.init,d),exist_ok=True)
    shutil.copy(os.path.join(A,'..','css','bubble.css'),os.path.join(a.init,'css'))
    for f in os.listdir(os.path.join(A,'fonts')):shutil.copy(os.path.join(A,'fonts',f),os.path.join(a.init,'assets','fonts'))
    print('Ready. Link css/bubble.css, put your page in '+a.init+' and copy sprites to '+os.path.join(a.init,'assets'));sys.exit()
if a.copy:
    bad=[i for i in a.copy if i not in byid]
    if bad:sys.exit('Unknown id: '+', '.join(bad)+'. Search first.')
    os.makedirs(a.to,exist_ok=True)
    for i in a.copy:shutil.copy(os.path.join(A,byid[i]['file']),a.to);print(os.path.join(a.to,i+'.webp'),'x'.join(map(str,byid[i]['size'])))
    sys.exit()
if a.list:hits=[x for x in cat if x['category']==a.list]
else:
    q=[w.rstrip('s') if len(w)>3 else w for w in ' '.join(a.query).lower().split()]
    def score(x):return sum(3 if w in x['id'].split('_') else 2 if w in x['tags'] else 1 if any(t.startswith(w) for t in x['tags']) else 0 for w in q)
    hits=sorted((x for x in cat if score(x)),key=lambda x:-score(x))[:a.limit]
if not hits:sys.exit('Nothing matches. Categories: '+', '.join(sorted({x['category'] for x in cat}))+'. If the object does not exist, render it: see references/blender.md')
for x in hits:print(f"{x['id']:<22}{x['category']:<11}{'x'.join(map(str,x['size'])):<10}{' '.join(x['tags'])}")
