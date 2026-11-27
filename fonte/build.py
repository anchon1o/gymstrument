import re,json,base64,os,shutil,datetime
VER=open('VERSION').read().strip()
VDATE=datetime.date.today().strftime('%d/%m/%Y')
OUT='../public'
h=open('template.html').read()
for k,cp in [('CLEF','1d11e'),('SHARP','266f'),('FLAT','266d'),('NAT','266e')]:
    p=open(f'glifos/g_{cp}.txt').read()
    p=re.sub(r'(\d+\.\d+)',lambda m:str(round(float(m.group(1)))),p)
    h=h.replace(f'__{k}__',p)
imgs=json.load(open('ill/imgs.json'))
os.makedirs(OUT+'/img',exist_ok=True)
paths={}
for k,v in imgs.items():
    head,b64=v.split(',',1)
    ext='webp' if 'webp' in head else 'png'
    open(f'{OUT}/img/{k}.{ext}','wb').write(base64.b64decode(b64))
    paths[k]=f'img/{k}.{ext}'
h=h.replace('__IMG__',json.dumps(paths)).replace('__VER__',VER).replace('__VDATE__',VDATE)
open(OUT+'/index.html','w').write(h)
open(OUT+'/sw.js','w').write(open('sw.tpl.js').read().replace('__VER__',VER))
json.dump({'v':VER,'date':VDATE},open(OUT+'/version.json','w'))
print('built',VER,VDATE,len(h))
