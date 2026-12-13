import json,re,os
from PIL import Image,ImageDraw,ImageFont,ImageOps
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
d=json.load(open(O+'/escopo.json'))
prop=[(k,v) for k,v in d.items() if not v['cat'] and ((v['units_per_pack'] or 1)>1 or (v['qtd_titulo'] or 1)>1 or (v['sale_format'] or '').lower()=='pack')]
prop.sort(key=lambda kv:(kv[1]['sku'] or '',kv[0]))
B=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',22); R=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',17)
C,RW,CW,CH=4,4,300,380; idx=[]
for s in range(0,len(prop),C*RW):
    sh=Image.new('RGB',(C*CW,RW*CH),'white'); dr=ImageDraw.Draw(sh)
    for j,(k,v) in enumerate(prop[s:s+C*RW]):
        x,y=(j%C)*CW,(j//C)*CH; n=s+j+1
        try:
            im=ImageOps.exif_transpose(Image.open(f'{O}/thumbs/{k}.jpg')).convert('RGB'); im.thumbnail((280,280)); sh.paste(im,(x+10+(280-im.width)//2,y+8+(280-im.height)//2))
        except Exception as e: dr.text((x+20,y+120),'sem capa',font=B,fill='red')
        q=max(v['units_per_pack'] or 1, v['qtd_titulo'] or 1)
        dr.rectangle((x+4,y+2,x+CW-4,y+CH-4),outline=(200,200,200))
        dr.text((x+10,y+292),f'#{n}  vende {q}',font=B,fill=(200,0,0))
        dr.text((x+10,y+320),f"{k} {v['sku'] or ''}"[:34],font=R,fill='black')
        dr.text((x+10,y+342),v['titulo'][:32],font=R,fill=(60,60,60))
        idx.append(dict(n=n,id=k,q=q,sku=v['sku'],titulo=v['titulo'],folha=s//(C*RW)+1,variacoes=v['variacoes'],nfotos=len(v['fotos']),up=v['units_per_pack'],qt=v['qtd_titulo']))
    sh.save(f'{O}/folha_{s//(C*RW)+1}.jpg',quality=85)
json.dump(idx,open(O+'/indice.json','w'),ensure_ascii=False,indent=1)
print(len(prop),'anúncios em',(len(prop)+15)//16,'folhas')
