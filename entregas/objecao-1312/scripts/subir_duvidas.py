# Sobe a imagem "TIRE SUAS DÚVIDAS" como 2ª foto. SÓ RODAR COM O "SIM" DO PAULO.
# Uso: python3 -I subir_duvidas.py N            -> sobe os próximos N do lote (para no primeiro erro)
#      python3 -I subir_duvidas.py MLB1 MLB2 ... -> sobe só esses
#      python3 -I subir_duvidas.py --desfazer MLB1 ... -> volta a lista de fotos de antes (backup do log)
import json,sys,requests,os,time
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S)
from mltok import tok,get
t,u=tok(); H={'Authorization':'Bearer '+t}
W='/home/user/eletricista-barueri/entregas/objecao-1312/lote'
L=[r for r in json.load(open(W+'/lote.json')) if r['status']=='gerado']
logf=W+'/subir_log.json'; log=json.load(open(logf)) if os.path.exists(logf) else {}
def salva(): json.dump(log,open(logf,'w'),indent=1)
args=sys.argv[1:]
if args and args[0]=='--desfazer':
    for i in args[1:]:
        old=log.get(i,{}).get('antes_ids')
        if not old: print(i,'sem backup'); continue
        r=requests.put(f'https://api.mercadolibre.com/items/{i}',headers=H,json={'pictures':[{'id':x} for x in old]})
        time.sleep(2); chk=[p['id'] for p in get('/items/'+i,t)['pictures']]
        print(i,'desfeito' if chk==old else 'CONFERIR',r.status_code); log[i]['desfeito']=chk==old; salva()
    sys.exit()
alvo=[a for a in args if a.startswith('MLB')] or [r['id'] for r in L if not log.get(r['id'],{}).get('ok')][:int(args[0]) if args else 0]
for i in alvo:
    if log.get(i,{}).get('ok'): continue
    it=get('/items/'+i,t)
    if it.get('variations'): log[i]={'ok':False,'nota':'tem variações: não mexi'}; salva(); print(i,'pulado: variações'); continue
    old=[p['id'] for p in it['pictures']]
    if len(old)>=12: log[i]={'ok':False,'nota':'já tem 12 fotos'}; salva(); print(i,'pulado: 12 fotos'); continue
    f=f'{W}/{i}_duvidas.jpg'
    r=requests.post('https://api.mercadolibre.com/pictures/items/upload',headers=H,files={'file':(os.path.basename(f),open(f,'rb'),'image/jpeg')})
    if not r.ok: print(i,'upload',r.status_code,r.text[:150]); break
    new=r.json()['id']; nova=[old[0],new]+old[1:]
    r=requests.put(f'https://api.mercadolibre.com/items/{i}',headers=H,json={'pictures':[{'id':x} for x in nova]})
    time.sleep(2)
    chk=[p['id'] for p in get('/items/'+i,t)['pictures']]
    ok=r.ok and chk==nova
    log[i]={'ok':ok,'put':r.status_code,'antes_ids':old,'nova_id':new,'depois_ids':chk,'err':None if r.ok else r.text[:200]}
    salva(); print(i,r.status_code,len(old),'->',len(chk),'OK' if ok else 'FALHOU',flush=True)
    if not ok: break
