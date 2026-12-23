#!/usr/bin/env python3
"""Open an HTML screen at phone sizes and list what a child would struggle with.

    python3 scripts/check_ui.py screen.html [--shots ./shots]
Needs: pip install playwright (and Chrome or `playwright install chromium`). Exit code 1 if anything fails.
"""
import argparse,os,pathlib,sys
from playwright.sync_api import sync_playwright
JS=r"""()=>{const out=[],vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>1&&r.height>1&&s.visibility!='hidden'&&s.display!='none'&&+s.opacity>.05};
const name=e=>(e.getAttribute('aria-label')||e.innerText||e.querySelector('img')?.alt||e.className||e.tagName).toString().trim().replace(/\s+/g,' ').slice(0,40);
const taps=[...document.querySelectorAll('button,a[href],[role=button],input,select')].filter(vis);
for(const e of taps){const r=e.getBoundingClientRect();if(r.width<47.5||r.height<47.5)out.push(['tap target under 48px',name(e),Math.round(r.width)+'x'+Math.round(r.height)]);
 if(!name(e)||(!e.innerText.trim()&&!e.getAttribute('aria-label')&&!e.querySelector('img[alt]:not([alt=""])')))out.push(['button without a name',e.className,''])}
const bar=e=>{while(e){if(/sticky|fixed/.test(getComputedStyle(e).position))return true;e=e.parentElement}return false};
for(let i=0;i<taps.length;i++)for(let j=i+1;j<taps.length;j++){if(taps[i].contains(taps[j])||taps[j].contains(taps[i])||bar(taps[i])!=bar(taps[j]))continue;const a=taps[i].getBoundingClientRect(),b=taps[j].getBoundingClientRect(),x=Math.min(a.right,b.right)-Math.max(a.left,b.left),y=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(x>1&&y>1)out.push(['tap targets overlap',name(taps[i])+' / '+name(taps[j]),''])}
if(document.documentElement.scrollWidth>innerWidth+1)out.push(['page scrolls sideways','',document.documentElement.scrollWidth+'px']);
const lum=c=>{const v=c.slice(0,3).map(x=>(x/=255)<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]},cols=s=>[...s.matchAll(/rgba?\(([^)]+)\)/g)].map(m=>m[1].split(/[ ,\/]+/).map(Number)).filter(c=>c.length<4||c[3]>.9);
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;const seen=new Set;
while(n=w.nextNode()){const t=n.textContent.trim(),e=n.parentElement;if(!t||!vis(e)||/^(SCRIPT|STYLE)$/.test(e.tagName))continue;const s=getComputedStyle(e),fs=parseFloat(s.fontSize);
 if(/\p{Extended_Pictographic}/u.test(t)&&!/^[\d#*©®™]+$/.test(t))out.push(['emoji used as a picture',t.slice(0,40),'']);
 if(fs<12)out.push(['text under 12px',t.slice(0,40),fs+'px']);
 if(e.scrollWidth>e.clientWidth+2&&s.display!='inline'&&e.clientWidth)out.push(['text cut or overflowing',t.slice(0,40),'']);
 if(parseFloat(s.webkitTextStrokeWidth)>1)continue;
 let b=e,bg=null;while(b&&!bg){const q=getComputedStyle(b),g=cols(q.backgroundImage);if(/url\(/.test(q.backgroundImage))break;if(g.length)bg=g;else{const c=cols(q.backgroundColor);if(c.length)bg=c}b=b.parentElement}
 const fg=cols(s.color)[0];if(bg&&fg){const c=Math.min(...bg.map(x=>{const a=lum(x),z=lum(fg);return(Math.max(a,z)+.05)/(Math.min(a,z)+.05)})),need=fs>=24||(fs>=18.66&&+s.fontWeight>=700)?3:4.5;if(c<need-.02){const k=t+s.color;if(!seen.has(k)){seen.add(k);out.push(['low contrast',t.slice(0,40),c.toFixed(1)+':1, needs '+need+':1'])}}}}
for(const i of document.images){if(!i.complete||!i.naturalWidth)out.push(['image not loading',i.getAttribute('src'),'']);else if(vis(i)&&getComputedStyle(i).objectFit=='fill'){const r=i.offsetWidth/i.offsetHeight,q=i.naturalWidth/i.naturalHeight;if(Math.abs(r/q-1)>.04)out.push(['picture stretched',i.getAttribute('src'),''])}}
for(const e of [...document.images,...taps]){if(!vis(e))continue;let q=e,free=false;while(q){if(/absolute|fixed/.test(getComputedStyle(q).position)&&!taps.includes(e))free=true;if(/auto|scroll/.test(getComputedStyle(q).overflowX))free=true;q=q.parentElement}const r=e.getBoundingClientRect();if(!free&&(r.right>innerWidth+2||r.left<-2))out.push(['cut off at the screen edge',e.getAttribute('src')||name(e),''])}
for(const c of document.querySelectorAll('.b-card')){const r=c.getBoundingClientRect();for(const e of c.querySelectorAll('button,img,.b-btn,.b-progress')){const q=e.getBoundingClientRect();if(vis(e)&&getComputedStyle(e).position!='absolute'&&(q.right>r.right+2||q.left<r.left-2||q.bottom>r.bottom+2)){out.push(['sticks out of its card',e.getAttribute('src')||name(e),'']);break}}}
const fold=[...document.querySelectorAll('.b-btn.b-lg')].find(vis);if(fold&&fold.getBoundingClientRect().bottom>innerHeight+1)out.push(['main button below the fold',name(fold),'']);
const big=[...document.querySelectorAll('.b-btn.b-lg')].filter(e=>vis(e)&&!e.disabled);if(big.length>1)out.push(['more than one main button',big.map(name).join(' / '),'']);return out}"""
def main():
    p=argparse.ArgumentParser();p.add_argument('file');p.add_argument('--shots');a=p.parse_args();url=a.file if '://' in a.file else pathlib.Path(a.file).resolve().as_uri();bad=0
    with sync_playwright() as pw:
        try:b=pw.chromium.launch()
        except Exception:b=pw.chromium.launch(channel='chrome')
        for w,h in((360,740),(412,892)):
            g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2);g.goto(url);g.wait_for_timeout(500);r=g.evaluate(JS);print(f'{w}x{h}:','OK' if not r else f'{len(r)} to fix')
            for k in r:print('  -',k[0]+':',k[1],k[2])
            bad+=len(r)
            if a.shots:os.makedirs(a.shots,exist_ok=True);g.screenshot(path=os.path.join(a.shots,f'{pathlib.Path(a.file).stem}-{w}.png'))
            g.close()
        b.close()
    sys.exit(bool(bad))
main()
