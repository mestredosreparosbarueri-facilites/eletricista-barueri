# Só leitura: varre as promoções de todos os anúncios (calc_1212.json) depois da retirada dos cupons
import json, sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc
ids=[r['id'] for r in json.load(open(S+'refaz1212/calc_1212.json'))]
def um(i):
    p=calc.G(f'/seller-promotions/items/{i}?app_version=v2')
    if not isinstance(p,list): return i,None,str(p)[:120]
    return i,[(x.get('type'),x.get('id'),x.get('name'),x.get('price')) for x in p if x.get('status')=='started'],None
with ThreadPoolExecutor(6) as ex: out=list(ex.map(um,ids))
cup=[(i,s) for i,s,e in out if s and any(t=='SELLER_COUPON_CAMPAIGN' for t,_,_,_ in s)]
err=[(i,e) for i,s,e in out if e]
oth=[(i,s) for i,s,e in out if s and not any(t=='SELLER_COUPON_CAMPAIGN' for t,_,_,_ in s)]
json.dump({i:(s if s is not None else e) for i,s,e in out},open(S+'refaz1212/scan_cupom_1212.json','w'),ensure_ascii=False,indent=1)
print('anúncios',len(ids),'com cupom ativo',len(cup),'erro na leitura',len(err),'com outra promoção ativa',len(oth))
for x in cup: print('CUPOM',x)
for x in oth: print('OUTRA',x)
for x in err[:15]: print('ERRO',x)
