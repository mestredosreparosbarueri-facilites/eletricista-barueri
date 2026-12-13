# Troca as fotos dos 23 anúncios (capa com a quantidade vendida + fotos internas corrigidas). SÓ RODAR COM O "SIM" DO PAULO.
# Uso: python3 -I subir_capas.py                      -> SIMULA (não grava nada): confere se cada anúncio ainda está igual ao plano
#      python3 -I subir_capas.py --subir MLB1 MLB2 ...  -> sobe só esses (para no primeiro erro)
#      python3 -I subir_capas.py --subir todos          -> sobe todos do plano, menos os de SEGURAR
#      python3 -I subir_capas.py --desfazer MLB1 ...    -> volta a lista de fotos de antes (backup no log)
import json,sys,os,time,requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
sys.path.insert(0,S); from mltok import tok,get
SEGURAR={'MLB5626078323'}   # lâmpada: espera o Paulo confirmar 2 unidades / 2 caixas e a ficha
MANTER={'MLB5626052633'}    # caixa 25: a capa antiga (1 caixa) vai para o fim, se o Paulo aprovar
P=json.load(open(O+'/plano.json')); logf=O+'/subir_log.json'; log=json.load(open(logf)) if os.path.exists(logf) else {}
def salva(): json.dump(log,open(logf,'w'),indent=1)
t,u=tok(); H={'Authorization':'Bearer '+t}; a=sys.argv[1:]
def lista_nova(i,ids,novos):
    n=list(ids)
    for s,nid in zip(P[i]['slots'],novos): n[s['pos']]=nid
    if i in MANTER: n.append(ids[0])
    return n
if a and a[0]=='--desfazer':
    for i in a[1:]:
        old=log.get(i,{}).get('antes_ids')
        if not old: print(i,'sem backup'); continue
        r=requests.put(f'https://api.mercadolibre.com/items/{i}',headers=H,json={'pictures':[{'id':x} for x in old]})
        time.sleep(2); chk=[p['id'] for p in get('/items/'+i,t)['pictures']]
        log[i]['desfeito']=chk==old; salva(); print(i,'desfeito' if chk==old else 'CONFERIR',r.status_code)
    sys.exit()
subir=a and a[0]=='--subir'
alvo=[x for x in P if x not in SEGURAR] if (subir and a[1:]==['todos']) else ([x for x in a[1:] if x.startswith('MLB')] if subir else list(P))
for i in alvo:
    if log.get(i,{}).get('ok'): print(i,'já feito'); continue
    it=get('/items/'+i,t); ids=[p['id'] for p in it['pictures']]
    igual=ids==P[i]['antes_ids'] and it['status']=='active' and not it.get('variations')
    trocas=' '.join(f"{s['slot']}@{s['pos']+1}" for s in P[i]['slots'])
    fim=len(ids)+(1 if i in MANTER else 0)
    if not subir:
        print(i,'igual ao plano' if igual else 'MUDOU: não subir','|',trocas,'| fotos',len(ids),'->',fim,'| SEGURAR' if i in SEGURAR else '','| capa antiga no fim' if i in MANTER else ''); continue
    if not igual: log[i]={'ok':False,'nota':'anúncio mudou desde o plano'}; salva(); print(i,'PULADO: mudou desde o plano'); break
    novos=[]
    for s in P[i]['slots']:
        r=requests.post('https://api.mercadolibre.com/pictures/items/upload',headers=H,files={'file':(os.path.basename(s['novo']),open(s['novo'],'rb'),'image/jpeg')})
        if not r.ok: print(i,'upload',s['slot'],r.status_code,r.text[:150]); sys.exit(1)
        novos.append(r.json()['id'])
    nova=lista_nova(i,ids,novos)
    if len(nova)>12: print(i,'passaria de 12 fotos'); sys.exit(1)
    r=requests.put(f'https://api.mercadolibre.com/items/{i}',headers=H,json={'pictures':[{'id':x} for x in nova]})
    time.sleep(2); chk=[p['id'] for p in get('/items/'+i,t)['pictures']]; ok=r.ok and chk==nova
    log[i]={'ok':ok,'put':r.status_code,'antes_ids':ids,'novos':dict(zip([s['slot'] for s in P[i]['slots']],novos)),'depois_ids':chk,'err':None if r.ok else r.text[:200]}
    salva(); print(i,r.status_code,len(ids),'->',len(chk),'OK' if ok else 'FALHOU',flush=True)
    if not ok: break
