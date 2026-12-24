import os,json
from PIL import Image
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'src-img'); O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
os.makedirs(O,exist_ok=True)
meta={}
for f in sorted(os.listdir(S)):
    n,e=os.path.splitext(f)
    if e!='.webp' or n=='logo': continue
    im=Image.open(os.path.join(S,f)).convert('RGB'); W,H=im.size
    ws=[w for w in (320,480,800,1200,1600) if w<W]+[min(W,2000 if n=='hero' else 1600)]
    ws=sorted(set(ws))
    for w in ws:
        h=round(H*w/W); r=im.resize((w,h),Image.LANCZOS)
        r.save(f'{O}/{n}-{w}.avif',quality=52,speed=4)
        r.save(f'{O}/{n}-{w}.webp',quality=74,method=6)
    # tiny blurred placeholder colour
    c=im.resize((1,1),Image.BOX).getpixel((0,0))
    meta[n]={'w':W,'h':H,'ws':ws,'bg':'#%02x%02x%02x'%c}
lg=Image.open(f'{S}/logo.webp'); 
for w in (272,): lg.resize((w,round(lg.height*w/lg.width)),Image.LANCZOS).save(f'{O}/logo-{w}.webp',quality=90,method=6)
json.dump(meta,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'imgmeta.json'),'w'),indent=0)
