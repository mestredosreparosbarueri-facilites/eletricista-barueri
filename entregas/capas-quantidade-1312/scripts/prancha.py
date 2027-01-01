import json,sys
from PIL import Image,ImageDraw,ImageFont
O='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/capa_qtd_1312'
d=json.load(open(O+'/escopo.json')); arq=sys.argv[1]; saida=sys.argv[2]
L=json.load(open(arq)); B=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',24); R=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',19)
T=380; C=2  # colunas de pares (antes | depois)
items=list(L.items()); rows=(len(items)+C-1)//C
sh=Image.new('RGB',(C*(2*T+40),rows*(T+80)),'white'); dr=ImageDraw.Draw(sh)
for j,(i,(f,n)) in enumerate(items):
    x,y=(j%C)*(2*T+40),(j//C)*(T+80)
    a=Image.open(f'{O}/thumbs/{i}.jpg').convert('RGB'); a.thumbnail((T,T)); b=Image.open(f).convert('RGB'); b.thumbnail((T,T))
    sh.paste(a,(x+10,y+60)); sh.paste(b,(x+T+20,y+60))
    dr.rectangle((x+10,y+60,x+T+10,y+T+60),outline=(210,210,210)); dr.rectangle((x+T+20,y+60,x+2*T+20,y+T+60),outline=(0,160,0),width=3)
    dr.text((x+10,y+4),f"{i}  vende {n}",font=B,fill=(200,0,0)); dr.text((x+10,y+32),d[i]['titulo'][:62],font=R,fill='black')
    dr.text((x+14,y+64),'HOJE',font=R,fill=(150,150,150)); dr.text((x+T+24,y+64),'NOVA',font=R,fill=(0,140,0))
sh.save(saida,quality=88); print(sh.size)
