import sys,os,requests,json,time;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
c=json.load(open('diag1112/cat2.json'));it=json.load(open('diag1112/items.json'))
ids=[i for i in c if (it[i].get('sku') or '').startswith('PLAY') and '-K' in it[i]['sku']]
log=[];out=[]
for i in ids:
    pr=requests.get(A+f'/seller-promotions/items/{i}?app_version=v2',headers=H).json()
    for x in pr if isinstance(pr,list) else []:
        if x.get('status') in('started','pending'):
            q=f"promotion_type={x['type']}"+(f"&promotion_id={x['id']}" if x.get('id') else '')
            r=requests.delete(A+f'/seller-promotions/items/{i}?{q}&app_version=v2',headers=H)
            log.append((i,x['type'],x.get('id'),x.get('price'),r.status_code,r.text[:150]))
time.sleep(5)
for i in ids:
    o=c[i];b=requests.get(A+f'/items/{i}',headers=H).json();P=b['price']
    prs=requests.get(A+f'/items/{i}/prices',headers=H).json().get('prices',[])
    promo=[x['amount'] for x in prs if x.get('type')=='promotion']
    ef=min(promo) if promo else P
    fa=requests.get(A+f'/sites/MLB/listing_prices?price={ef:.2f}&listing_type_id={o["lt"]}&category_id={o["cat"]}',headers=H).json()['sale_fee_amount']
    m=ef-o['custo']-0.04*ef-fa-o['frete']-0.65
    out.append({'sku':it[i]['sku'],'id':i,'preco':ef,'promo_restante':promo,'custo':o['custo'],'cstat':o['cstat'],'tarifa':fa,'frete':o['frete'],'mc':round(m,2),'pct':round(m/ef*100,1),'p8':o['p8']})
json.dump({'log':log,'margens':out},open('diag1112/painel_sem_promo.json','w'),ensure_ascii=False,indent=1)
print('removidas',len(log),[l for l in log if l[4]!=200])
for x in sorted(out,key=lambda x:x['sku']): print(x['sku'],x['preco'],x['promo_restante'],x['custo'],x['cstat'][:4],x['tarifa'],x['frete'],x['mc'],x['pct'],x['p8'])
