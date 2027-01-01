import sys,os,json,time
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';sys.path.insert(1,S);os.chdir(S)
from mltok import tok,get
t,u=tok()
E='/home/user/eletricista-barueri/entregas/custos-nf/'
def G(p):
    for k in range(4):
        try: return get(p,t)
        except Exception as e:
            if '429' in str(e): time.sleep(3);continue
            return {'_erro':str(e)[:200]}
    return {}
cost={}
for r in json.load(open('marg1212/cat_all.json')):
    if r.get('custo') and r.get('st')=='CONFIRMADO': cost[r['id']]=(r['custo'],r.get('fonte'))
for r in json.load(open('marg1212/resultado.json')): cost[r['id']]=(r['custo'],r['fonte'])
for f in ['precos_7pct_1212.json','catalogo_precos_1212.json','play_kits_5pct_1212.json']:
    for r in json.load(open(E+f)):
        if r.get('custo') and r['id'] not in cost: cost[r['id']]=(r['custo'],f)
for r in json.load(open(E+'catalogo_precos_1212_custos_corrigidos.json')):
    cost[r['id']]=(r['custo'],r['fonte'])
cost['MLB5372142445']=(26.50,'NF 1061986')
ids=[];off=0
while True:
    r=G(f'/users/{u}/items/search?status=active&limit=100&offset={off}');ids+=r.get('results',[]);off+=100
    if off>=r.get('paging',{}).get('total',0):break
def custos(it,P):
    lp=G(f"/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={it['listing_type_id']}&category_id={it['category_id']}")
    fr=G(f'/users/{u}/shipping_options/free?item_id={it["id"]}&item_price={P:.2f}').get('coverage',{}).get('all_country',{}).get('list_cost')
    return lp.get('sale_fee_amount'),fr
out=[]
for i in ids:
    it=G(f'/items/{i}?attributes=id,title,price,listing_type_id,category_id,catalog_listing,sold_quantity,available_quantity')
    pr=G(f'/seller-promotions/items/{i}?app_version=v2')
    promos=pr if isinstance(pr,list) else []
    c=cost.get(i)
    row={'id':i,'t':it.get('title','')[:50],'preco':it.get('price'),'cat':it.get('catalog_listing'),'vend':it.get('sold_quantity'),'custo':c,'promos':[]}
    for p in promos:
        P0=it['price']
        bp=p.get('price') or p.get('max_discounted_price') or p.get('suggested_discounted_price')
        sp=p.get('seller_percentage');mp=p.get('meli_percentage')
        x={'tipo':p.get('type'),'nome':p.get('name'),'status':p.get('status'),'preco_cliente':bp,'orig':p.get('original_price'),'seller_pct':sp,'meli_pct':mp,'min':p.get('min_discounted_price'),'max':p.get('max_discounted_price'),'sug':p.get('suggested_discounted_price'),'fim':p.get('finish_date')}
        if c and bp:
            rec=P0*(1-sp/100) if (sp is not None and mp) else bp
            fee,fr=custos(it,bp)
            if fee is not None and fr is not None:
                mc=rec-c[0]-0.04*bp-fee-fr-0.65
                x.update(receita=round(rec,2),taxa=fee,frete=fr,mc=round(mc,2),m=round(100*mc/bp,1))
        row['promos'].append(x)
    out.append(row)
    print(i,row['preco'],bool(c),[(x['tipo'],x['status'],x['preco_cliente'],x.get('m')) for x in row['promos']],flush=True)
json.dump(out,open('plano1212/promo_scan.json','w'),ensure_ascii=False,indent=1)
