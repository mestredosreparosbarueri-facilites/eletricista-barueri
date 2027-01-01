# Refaz a foto "QUANTAS VÊM?" de 10/12 (mesmo texto) com a imagem de N unidades. teste = com a foto antiga (prova de igualdade).
import sys, json
from PIL import Image, ImageChops, ImageOps
from rembg import remove
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
modo=sys.argv[1]
g={'__name__':'x'}; exec(open(S+'/fotos_ml/montar.py').read().split("if __name__=='__main__':")[0], g)
Q=json.load(open(O+'/quantas_pos.json')); res={}
for i,q in Q.items():
    if modo=='nova':
        im=ImageOps.exif_transpose(Image.open(f'{O}/novas/{i}.jpg')).convert('RGB')
        c=remove(im,session=g['SES']); c=c.crop(c.getbbox()); g['_cut'][(i,0)]=c
    sl=g['slideA'](i,g['dados'][i]); f=f'{O}/quantas/{modo}_{i}.jpg'; sl.save(f,quality=90)
    if modo=='teste':
        a=Image.open(f).convert('L'); b=Image.open(q['arquivo']).convert('L')
        h=ImageChops.difference(a,b).histogram(); res[i]=f'{100*sum(h[16:])/(a.width*a.height):.2f}% diferentes'
    else: res[i]=f
print(json.dumps(res,indent=0))
