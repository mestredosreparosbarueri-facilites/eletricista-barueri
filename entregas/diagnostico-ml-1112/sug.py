import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
r=requests.get(A+'/suggestions/user/3345968017/items',headers=H,timeout=30); print(r.status_code,r.text[:300])
j=r.json(); ids=j.get('items') or j.get('results') or []
print('itens com sugestao',len(ids))
def d(i):
    q=requests.get(A+f'/suggestions/items/{i}/details',headers=H,timeout=30); return i,q.json() if q.status_code==200 else {'err':q.status_code}
with ThreadPoolExecutor(8) as ex: det=dict(ex.map(d,ids[:200]))
json.dump(det,open('diag1112/sugestoes_preco.json','w'),ensure_ascii=False)
k=next(iter(det.values()),{}); print(json.dumps(k,ensure_ascii=False)[:900])
