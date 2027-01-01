# Refaz a foto "TIRE SUAS DÚVIDAS" (mesmo texto já publicado) trocando só a imagem do produto pela capa nova.
# Uso: duvidas.py teste  -> gera com a foto ANTIGA e compara com a publicada (prova de que o texto sai igual)
#      duvidas.py nova   -> gera com a capa nova
import sys, json, shutil, os
from PIL import Image, ImageChops
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
modo=sys.argv[1]
code=open(S+'/objecao_1312/gera_lote.py').read().split("esc=[v for v in C.values()")[0]
code=code.replace("OUT=S+'/objecao_1312/lote'","OUT=S+'/capa_qtd_1312/duvidas/'+MODO").replace("src=f'{S}/objecao_1312/src/{iid}.jpg'","src=f'{S}/capa_qtd_1312/srcnova/'+MODO+f'/{iid}.jpg'")
PUB='/home/user/eletricista-barueri/entregas/objecao-1312/lote'
LOG=json.load(open(PUB+'/subir_log.json'))
ids=[i for i in list(json.load(open(O+'/novas_A.json')))+list(json.load(open(O+'/novas_B.json'))) if LOG.get(i,{}).get('ok')]
os.makedirs(f'{O}/duvidas/{modo}',exist_ok=True); os.makedirs(f'{O}/srcnova/{modo}',exist_ok=True)
for i in ids:
    shutil.copy(f'{S}/objecao_1312/src/{i}.jpg' if modo=='teste' else f'{O}/novas/{i}.jpg', f'{O}/srcnova/{modo}/{i}.jpg')
g={'MODO':modo,'__name__':'x'}; exec(code,g)
res={}
for i in ids:
    r=g['slide'](i, g['FQ'].get(i,{}).get('faq',[]) if isinstance(g['FQ'].get(i),dict) else g['FQ'].get(i,[]))
    f=f'{O}/duvidas/{modo}/{i}_duvidas.jpg'
    if r['status']!='gerado': res[i]=r['status']+': '+r.get('motivo',''); continue
    if modo=='teste':
        a=Image.open(f).convert('L'); b=Image.open(f'{PUB}/{i}_duvidas.jpg').convert('L')
        h=ImageChops.difference(a,b).histogram(); dif=sum(h[16:])/(a.width*a.height)
        res[i]=f'pixels diferentes (>15): {100*dif:.2f}%'
    else: res[i]='gerado'
print(json.dumps(res,indent=0,ensure_ascii=False))
