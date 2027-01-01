import sys,os,requests,json,datetime,urllib.request;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';U='3345968017';D='diag1112/'
def g(u):
    for t in range(3):
        try:
            r=requests.get(A+u,headers=H,timeout=40)
            if r.status_code==429: import time;time.sleep(2);continue
            return r.status_code,r.json()
        except Exception as e: err=str(e)
    return 0,{}
# 1 itens ativos
ids=[];off=0;sid=None
while True:
    c,j=g(f'/users/{U}/items/search?status=active&search_type=scan&limit=100'+(f'&scroll_id={sid}' if sid else ''))
    r=j.get('results',[]); 
    if not r: break
    ids+=r; sid=j.get('scroll_id')
ids=list(dict.fromkeys(ids)); print('ativos',len(ids))
items={}
def one(i):
    c,b=g(f'/items/{i}')
    if c!=200: print('ERRO item',i,c); return None
    sku=next((a.get('value_name') for a in b.get('attributes',[]) if a['id']=='SELLER_SKU'),None)
    return {'id':b['id'],'title':b['title'],'price':b['price'],'orig':b.get('original_price'),'catalog':b.get('catalog_listing'),'cpid':b.get('catalog_product_id'),'cat':b['category_id'],'lt':b['listing_type_id'],'stock':b['available_quantity'],'sold':b.get('sold_quantity'),'npics':len(b.get('pictures',[])),'sku':sku,'free':(b.get('shipping') or {}).get('free_shipping'),'logi':(b.get('shipping') or {}).get('logistic_type'),'nvar':len(b.get('variations') or []),'varskus':[next((a.get('value_name') for a in v.get('attributes',[]) if a['id']=='SELLER_SKU'),None) for v in (b.get('variations') or [])],'created':b.get('date_created')}
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,ids):
        if r: items[r['id']]=r
print('detalhados',len(items))
# 2 performance + 3 visitas
def perf(i):
    c,j=g(f'/item/{i}/performance'); 
    pend=[]
    for b in j.get('buckets',[]):
        for v in b.get('variables',[]):
            for r in v.get('rules',[]):
                if r['status']!='COMPLETED': pend.append(r['key'])
    c2,v=g(f'/items/{i}/visits/time_window?last=30&unit=day')
    return i,{'score':j.get('score'),'level':j.get('level'),'pend':pend,'visits30':v.get('total_visits')}
with ThreadPoolExecutor(8) as ex:
    for i,p in ex.map(perf,list(items)): items[i].update(p)
json.dump(items,open(D+'items.json','w'),ensure_ascii=False)
# 4 pedidos 60d
since=(datetime.datetime.now(datetime.UTC)-datetime.timedelta(days=60)).strftime('%Y-%m-%dT00:00:00.000-00:00')
orders=[];off=0
while True:
    c,j=g(f'/orders/search?seller={U}&order.date_created.from={since}&sort=date_desc&limit=50&offset={off}')
    r=j.get('results',[]); orders+=r
    if len(r)<50 or off>2000: break
    off+=50
print('pedidos60',len(orders))
def ship(o):
    sh=(o.get('shipping') or {}).get('id'); cost=None
    if sh:
        c,j=g(f'/shipments/{sh}/costs'); 
        s=[x for x in j.get('senders',[]) if str(x.get('user_id'))==U]
        cost=s[0].get('cost') if s else None
    return {'id':o['id'],'date':o['date_created'],'status':o['status'],'pack':o.get('pack_id'),'ship_cost':cost,'items':[{'id':it['item']['id'],'sku':it['item'].get('seller_sku'),'qty':it['quantity'],'unit':it['unit_price'],'fee':it.get('sale_fee')} for it in o['order_items']],'total':o.get('total_amount')}
with ThreadPoolExecutor(8) as ex: od=list(ex.map(ship,orders))
json.dump(od,open(D+'orders60.json','w'),ensure_ascii=False)
# 5 custos FluxoPro
env=dict(l.strip().split('=',1) for l in open('fluxopro/fp.env') if '=' in l)
req=urllib.request.Request('https://base44.app/api/apps/699a39bd7c634ada87425d0e/entities/StockItem?limit=5000',headers={'Authorization':'Bearer '+env['FP_TOKEN']})
fp=json.load(urllib.request.urlopen(req,timeout=60)); json.dump(fp,open(D+'fp_stock.json','w'),ensure_ascii=False); print('fp itens',len(fp))
# 6 ptw catalogo
def ptw(i):
    c,j=g(f'/items/{i}/price_to_win?siteId=MLB&version=v2'); return i,{'ptw_status':j.get('status'),'ptw':j.get('price_to_win'),'winner':(j.get('winner') or {}).get('item_id'),'winner_price':(j.get('winner') or {}).get('price'),'boosts':[b.get('id') for b in (j.get('winner') or {}).get('boosts',[]) if b.get('status')=='boosted'] if j.get('winner') else None}
cat=[i for i,x in items.items() if x['catalog']]
with ThreadPoolExecutor(6) as ex:
    for i,p in ex.map(ptw,cat): items[i].update(p)
json.dump(items,open(D+'items.json','w'),ensure_ascii=False)
print('catalogo',len(cat))
