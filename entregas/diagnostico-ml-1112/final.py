import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';D='diag1112/'
it=json.load(open(D+'items.json')); cu=json.load(open(D+'custos.json')); sin=json.load(open(D+'sinaleiro60.json'))
# catalogo: margem no ptw (fee via listing_prices, frete 6.85 se <79 senao PROVISORIO 18.15 - regra skill A2 sem frete real -> marcar)
cat=[x for x in it.values() if x['catalog']]
def m(x):
    P=x.get('ptw') or x['price']; c=cu[x['id']]['custo']
    r=requests.get(A+f"/sites/MLB/listing_prices?price={P}&listing_type_id={x['lt']}&category_id={x['cat']}",headers=H,timeout=30).json()
    sf=(r.get('sale_fee_details') or {}) if isinstance(r,dict) else {}
    fee=r.get('sale_fee_amount') if isinstance(r,dict) else None
    fr=6.85 if P<79 else 18.15
    mc=None if (c is None or fee is None) else P-c-0.04*P-fee-fr-0.65
    return {'id':x['id'],'title':x['title'][:38],'status':x.get('ptw_status'),'price':x['price'],'ptw':x.get('ptw'),'winner_price':x.get('winner_price'),'boosts':x.get('boosts'),'custo':c,'cstat':cu[x['id']]['status'],'fee':fee,'frete_est':fr,'mc_ptw':None if mc is None else round(mc,2),'pct_ptw':None if mc is None else round(mc/P*100,1),'visits30':x.get('visits30')}
with ThreadPoolExecutor(6) as ex: cm=list(ex.map(m,cat))
json.dump(cm,open(D+'catalogo_ptw.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
comp=[r for r in cm if r['status']=='competing']
print('competing',len(comp),'com custo',sum(1 for r in comp if r['pct_ptw'] is not None),'ptw>=10%',sum(1 for r in comp if (r['pct_ptw'] or -99)>=10))
for r in sorted([r for r in comp if (r['pct_ptw'] or -99)>=10],key=lambda r:-(r['visits30'] or 0)): print('DISPUTAVEL',r)
print('suspeitos ptw<custo',[ (r['id'],r['ptw'],r['custo']) for r in comp if r['custo'] and r['ptw'] and r['ptw']<r['custo']][:10])
print('winning',[(r['id'],r['title'][:25],r['price'],r['pct_ptw']) for r in cm if r['status'] in('winning','sharing_first_place')])
