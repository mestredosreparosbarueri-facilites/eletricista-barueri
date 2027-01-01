# SÓ LEITURA. Monta o plano de troca de fotos dos 23 anúncios: qual foto (id) sai de qual posição e qual arquivo entra.
import json,sys,os,requests
from PIL import Image,ImageOps,ImageChops,ImageStat
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
sys.path.insert(0,S); from mltok import tok,get
t,u=tok()
LOG=json.load(open('/home/user/eletricista-barueri/entregas/objecao-1312/lote/subir_log.json'))
Q=json.load(open(O+'/quantas_pos.json')); A=json.load(open(O+'/novas_A.json')); B=json.load(open(O+'/novas_B.json'))
def baixa(url,f):
    if not os.path.exists(f):
        r=requests.get(url.replace('-O.jpg','-F.jpg'),timeout=30)
        if r.status_code!=200 or len(r.content)<3000: r=requests.get(url,timeout=30)
        open(f,'wb').write(r.content)
    return f
def dist(a,b):
    x=ImageOps.exif_transpose(Image.open(a)).convert('L').resize((48,48)); y=ImageOps.exif_transpose(Image.open(b)).convert('L').resize((48,48))
    return round(ImageStat.Stat(ImageChops.difference(x,y)).mean[0]/255,3)
plano={}; erros=[]
for i in list(A)+list(B):
    it=get('/items/'+i,t); ps=it['pictures']; ids=[p['id'] for p in ps]
    os.makedirs(f'{O}/plano/{i}',exist_ok=True)
    sl=[{'slot':'capa','pos':0,'novo':A.get(i,B.get(i))[0]}]
    tid=LOG.get(i,{}).get('nova_id') if LOG.get(i,{}).get('ok') else None
    if tid:
        if tid in ids: sl.append({'slot':'tire','pos':ids.index(tid),'novo':f'{O}/duvidas/nova/{i}_duvidas.jpg'})
        else: erros.append(f'{i}: foto TIRE {tid} não está mais no anúncio')
    if i in Q:
        if Q[i]['pic'] in ids: sl.append({'slot':'quantas','pos':ids.index(Q[i]['pic']),'novo':f'{O}/quantas/nova_{i}.jpg'})
        else: erros.append(f'{i}: foto QUANTAS {Q[i]["pic"]} não está mais no anúncio')
    if i in B:
        for n,nome in [(2,'oquevem'),(4,'caixinha')]:
            sl.append({'slot':nome,'pos':n,'novo':f'{O}/novas/{i}_{n}.jpg'})
    for s in sl:
        s['id_sai']=ids[s['pos']]; s['hoje']=baixa(ps[s['pos']]['secure_url'] or ps[s['pos']]['url'],f'{O}/plano/{i}/{s["slot"]}.jpg')
        im=Image.open(s['novo']); s['novo_px']=im.size
        if i in B and s['slot'] in ('oquevem','caixinha'):
            s['confere_src']=dist(s['hoje'],f'{O}/src/{i}/{s["pos"]}.jpg')
            if s['confere_src']>0.05: erros.append(f'{i}: posição {s["pos"]} mudou desde a folha de fontes ({s["confere_src"]})')
    poss=[s['pos'] for s in sl]
    if len(set(poss))!=len(poss): erros.append(f'{i}: posições repetidas {poss}')
    plano[i]={'status':it['status'],'variacoes':len(it.get('variations') or []),'antes_ids':ids,'n_fotos':len(ids),'slots':sl}
    if it['status']!='active' or it.get('variations'): erros.append(f'{i}: status {it["status"]} / variações {len(it.get("variations") or [])}')
json.dump(plano,open(O+'/plano.json','w'),indent=1,ensure_ascii=False)
print('anúncios',len(plano),'| trocas',sum(len(v['slots']) for v in plano.values()))
for i,v in plano.items(): print(i,v['status'],v['n_fotos'],'fotos |',' '.join(f"{s['slot']}@{s['pos']}{'' if 'confere_src' not in s else '('+str(s['confere_src'])+')'}" for s in v['slots']),'|',set(tuple(s['novo_px']) for s in v['slots']))
print('ERROS:',erros or 'nenhum')
