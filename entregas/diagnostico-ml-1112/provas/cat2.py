import sys,os,requests,json,re,time;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';D='diag1112/'
it=json.load(open(D+'items.json'));cu=json.load(open(D+'custos.json'));comp=json.load(open(D+'completa.json'))
nf=json.load(open(D+'nf_ultima.json'));old=json.load(open('custo_por_ean_nf.json'))
def g(u):
    for t in range(4):
        try:
            r=requests.get(A+u,headers=H,timeout=30)
            if r.status_code==429: time.sleep(3);continue
            return r.json()
        except Exception: time.sleep(1)
    return {}
def work(i):
    b=g(f'/items/{i}');x=it[i];o={'id':i,'title':b.get('title'),'status':b.get('status'),'price':b.get('price'),'catalog':b.get('catalog_listing')}
    o['gtin']=next((a.get('value_name') for a in b.get('attributes',[]) if a['id']=='GTIN'),None)
    p=g(f'/items/{i}/prices');pr=p.get('prices',[]) if isinstance(p,dict) else []
    promo=[q['amount'] for q in pr if q.get('type')=='promotion'];o['promo']=min(promo) if promo else None
    o['efetivo']=o['promo'] or o['price']
    if o['catalog']:
        w=g(f'/items/{i}/price_to_win?siteId=MLB&version=v2')
        o.update({'ptw_status':w.get('status'),'ptw':w.get('price_to_win'),'winner_price':(w.get('winner') or {}).get('price'),'winner_boosts':[k['id'] for k in (w.get('winner') or {}).get('boosts',[]) if k.get('status')=='boosted'] if w.get('winner') else None,
                  'meus_boosts':[ (k['id'],k.get('status')) for k in w.get('boosts',[])],'visits_ptw':w.get('visit_share')})
    # custo
    e=o['gtin'];c0=cu[i]['custo']
    if e and e in nf:
        u=nf[e]['custo_un'];n=1
        m=re.search(r'\bkit\s*(?:c/|com)?\s*(\d+)',(o['title'] or '').lower())
        if m: n=int(m.group(1))
        elif c0 and e in old and old[e]['custo']: n=max(1,round(c0/old[e]['custo']))
        o.update({'custo':round(u*n,2),'cstat':'CONFIRMADO','fonte':f"NF {nf[e]['nf']} de {nf[e]['data']} ({nf[e]['desc']}) x{n}",'custo_antigo':c0})
    else:
        o.update({'custo':c0,'cstat':cu[i]['status'],'fonte':cu[i]['fonte'],'custo_antigo':c0})
    o['frete']=comp[i]['frete_list'];o['lt']=x['lt'];o['cat']=x['cat'];o['visits30']=x['visits30']
    return o
with ThreadPoolExecutor(8) as ex: res={o['id']:o for o in ex.map(work,list(it))}
json.dump(res,open(D+'cat2_base.json','w'),ensure_ascii=False)
import collections
print(collections.Counter(o['cstat'] for o in res.values()),'gtin',sum(1 for o in res.values() if o['gtin']),'mudou custo',sum(1 for o in res.values() if o['custo']!=o['custo_antigo']))
for o in res.values():
    if o['custo'] and o['custo_antigo'] and abs(o['custo']-o['custo_antigo'])>0.05: print(o['id'],(o['title'] or '')[:40],o['custo_antigo'],'->',o['custo'],o['fonte'][:60])
