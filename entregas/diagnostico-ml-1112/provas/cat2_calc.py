import sys,os,requests,json,time;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';D='diag1112/'
b=json.load(open(D+'cat2_base.json'));FEE={}
def fee(P,lt,cat):
    k=(round(P,2),lt,cat)
    if k not in FEE:
        for t in range(4):
            try: FEE[k]=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={lt}&category_id={cat}',headers=H,timeout=30).json()['sale_fee_amount'];break
            except Exception: time.sleep(2)
    return FEE.get(k)
def m(o,P):
    fa=fee(P,o['lt'],o['cat']);mc=P-o['custo']-0.04*P-fa-o['frete']-0.65;return round(mc,2),round(mc/P*100,1),fa
def alvo(o,pct):
    lo,hi=o['custo'],max(o['custo']*4,o['custo']+60)
    for _ in range(25):
        mid=(lo+hi)/2
        if m(o,mid)[1]>=pct: hi=mid
        else: lo=mid
    return round(hi+0.004,2)
def work(o):
    if o['custo'] is None or o['frete'] is None or not o['efetivo']: return o
    o['mc_atual'],o['pct_atual'],o['fee_atual']=m(o,o['efetivo'])
    o['p0']=alvo(o,0.0);o['p8']=alvo(o,8.0);o['p10']=alvo(o,10.0)
    if o.get('catalog') and o.get('ptw'):
        o['mc_ptw'],o['pct_ptw'],o['fee_ptw']=m(o,o['ptw'])
    return o
with ThreadPoolExecutor(6) as ex: res=list(ex.map(work,b.values()))
json.dump({o['id']:o for o in res},open(D+'cat2.json','w'),ensure_ascii=False)
print('ok',len(res))
