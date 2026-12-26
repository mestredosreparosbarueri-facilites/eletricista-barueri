# Prancha por anúncio: cada foto que muda, HOJE -> NOVA. Uso: prancha_final.py A|B saida.jpg
import json,sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
O='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/capa_qtd_1312'
P=json.load(open(O+'/plano.json')); E=json.load(open(O+'/escopo.json')); G=json.load(open(O+f'/novas_{sys.argv[1]}.json'))
B=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',22); R=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',17)
NOME={'capa':'CAPA','tire':'TIRE SUAS DÚVIDAS','quantas':'QUANTAS VÊM?','oquevem':'O QUE VEM NO KIT','caixinha':'CAIXINHA 4x2'}
T=250; GAP=12; PAR=2*T+GAP+34; ids=list(G); ns=max(len(P[i]['slots']) for i in ids)
sh=Image.new('RGB',(ns*PAR+20,len(ids)*(T+92)),'white'); dr=ImageDraw.Draw(sh)
for r,i in enumerate(ids):
    y=r*(T+92); dr.text((10,y+6),f"{i} · vende {G[i][1]} · {E[i]['titulo'][:80]}",font=B,fill=(200,0,0))
    for k,s in enumerate(P[i]['slots']):
        x=10+k*PAR; dr.text((x,y+36),f"foto {s['pos']+1}: {NOME[s['slot']]}",font=R,fill=(40,40,40))
        for j,(f,cor,rot) in enumerate([(s['hoje'],(200,200,200),'HOJE'),(s['novo'],(0,150,0),'NOVA')]):
            im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); im.thumbnail((T,T)); xx=x+j*(T+GAP)
            sh.paste(im,(xx,y+60)); dr.rectangle((xx,y+60,xx+T,y+60+T),outline=cor,width=1 if j==0 else 3)
            dr.text((xx+4,y+62),rot,font=R,fill=(150,150,150) if j==0 else (0,130,0))
        dr.text((x+T+GAP//2-6,y+60+T//2-12),'',font=B,fill='black')
sh.save(sys.argv[2],quality=86); print(sys.argv[2],sh.size)
