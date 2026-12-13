# Baixa todas as fotos (tamanho F) de anúncios escolhidos e monta uma folha por anúncio (1 linha) para escolher a foto de 1 unidade.
import sys,json,os,requests
from PIL import Image,ImageDraw,ImageFont,ImageOps
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
d=json.load(open(O+'/escopo.json'))
ids=sys.argv[2].split(','); nome=sys.argv[1]
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',20)
T=190; rows=[]
for i in ids:
    v=d[i]; os.makedirs(f'{O}/src/{i}',exist_ok=True); ths=[]
    for n,p in enumerate(v['fotos']):
        f=f'{O}/src/{i}/{n}.jpg'
        if not os.path.exists(f):
            u=p['url'].replace('-O.jpg','-F.jpg').replace('-O.webp','-F.webp')
            r=requests.get(u,timeout=30)
            if r.status_code!=200 or len(r.content)<3000: r=requests.get(p['url'],timeout=30)
            open(f,'wb').write(r.content)
        im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); im.thumbnail((T,T)); ths.append(im)
    rows.append((i,v,ths))
W=10*(T+6)+10; H=len(rows)*(T+34)
sh=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(sh)
for r,(i,v,ths) in enumerate(rows):
    y=r*(T+34); dr.text((6,y+2),f"{i} {v['sku']} | {v['titulo'][:70]}",font=F,fill=(200,0,0))
    for n,im in enumerate(ths): sh.paste(im,(6+n*(T+6),y+28)); dr.text((8+n*(T+6),y+30),str(n),font=F,fill='blue')
sh.save(f'{O}/fontes_{nome}.jpg',quality=85); print('ok',nome,len(rows))
