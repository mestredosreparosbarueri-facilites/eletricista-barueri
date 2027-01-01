# Conferência final dos 75 arquivos que vão subir (só leitura): tamanho, fundo branco e ocupação das capas;
# nas fotos com texto, onde a imagem mudou em relação à versão antiga gerada pelo mesmo código (prova de que o texto não mudou).
import json,os
from PIL import Image,ImageChops
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
P=json.load(open(O+'/plano.json')); K=json.load(open(O+'/novas_B_slides.json'))
def antigo(i,s):
    if s=='tire': return f'{O}/duvidas/teste/{i}_duvidas.jpg'
    if s=='quantas': return f'{O}/quantas/teste_{i}.jpg'
    if s=='oquevem': return f'{S}/k1112b/el/{K[i]}_2.jpg'
    if s=='caixinha': return f'{S}/k1112b/el/{K[i]}_4.jpg'
res={}; prob=[]
for i,v in P.items():
    for s in v['slots']:
        f=s['novo']; im=Image.open(f); r={'arquivo':os.path.basename(f),'px':f'{im.width}x{im.height}','fmt':im.format,'kb':round(os.path.getsize(f)/1024)}
        if im.size!=(1200,1200) or im.format!='JPEG': prob.append(f'{i} {s["slot"]}: {r}')
        g=im.convert('RGB')
        if s['slot']=='capa':
            px=g.load(); W=g.width; borda=[px[x,y] for x in range(W) for y in (0,1,2,W-3,W-2,W-1)]+[px[x,y] for y in range(W) for x in (0,1,2,W-3,W-2,W-1)]
            r['borda_min']=min(min(c) for c in borda)
            m=ImageChops.difference(g,Image.new('RGB',g.size,'white')).convert('L').point(lambda q:255 if q>8 else 0); bb=m.getbbox()
            r['ocupacao_area_pct']=round(100*(bb[2]-bb[0])*(bb[3]-bb[1])/W/W); r['lado_maior_pct']=round(100*max(bb[2]-bb[0],bb[3]-bb[1])/W)
            if r['borda_min']<250: prob.append(f'{i} capa: borda não branca ({r["borda_min"]})')
        else:
            a=Image.open(antigo(i,s['slot'])).convert('L')
            d=ImageChops.difference(a,g.convert('L')).point(lambda q:255 if q>24 else 0); bb=d.getbbox()
            r['regiao_mudou']=bb; r['regiao_pct']=round(100*(bb[2]-bb[0])*(bb[3]-bb[1])/1200/1200,1) if bb else 0
        res.setdefault(i,{})[s['slot']]=r
json.dump(res,open(O+'/checagem_final.json','w'),indent=1)
for i,v in res.items():
    print(i,' | '.join(f"{k}:{x['kb']}KB"+(f" borda{x['borda_min']} área{x['ocupacao_area_pct']}% lado{x['lado_maior_pct']}%" if k=='capa' else f" mudou{tuple(x['regiao_mudou']) if x['regiao_mudou'] else '-'}") for k,x in v.items()))
print('PROBLEMAS:',prob or 'nenhum')
