# uso: python3 medir.py AAAA-MM-DD AAAA-MM-DD  (somente leitura)
import sys,json,urllib.request
exec(open('/tmp/claude-0/s/387704906097/scratchpad/steck_apl.py').read())
de,ate=sys.argv[1:3]
def A(u):return json.loads(urllib.request.urlopen(urllib.request.Request('https://api.mercadolibre.com'+u,headers={'Authorization':'Bearer '+T,'api-version':'2'}),timeout=30).read())
M='clicks,prints,cost,acos,direct_amount,indirect_amount,total_amount,units_quantity,direct_units_quantity,indirect_units_quantity,organic_units_quantity,organic_units_amount';D={};o=0
while 1:
    r=A(f'/advertising/MLB/advertisers/3592855/product_ads/ads/search?limit=100&offset={o}&date_from={de}&date_to={ate}&metrics={M}');o+=100
    for x in r['results']:D[x['item_id']]=dict(status=x['status'],**{k:(x.get('metrics') or {}).get(k,0) or 0 for k in M.split(',')})
    if o>=r['paging']['total']:break
V={};fat=0;n=0;o=0
while 1:
    s,b=ml('GET',f'/orders/search?seller=3345968017&order.date_created.from={de}T00:00:00.000-03:00&order.date_created.to={ate}T23:59:59.000-03:00&limit=50&offset={o}',None)
    assert s==200,(s,str(b)[:200])
    for x in b['results']:
        if x['status']!='paid':continue
        n+=1
        for q in x['order_items']:
            v=q['quantity']*q['unit_price'];fat+=v;z=V.setdefault(q['item']['id'],[0,0]);z[0]+=q['quantity'];z[1]=round(z[1]+v,2)
    o+=50
    if o>=b['paging']['total']:break
c=sum(d['cost'] for d in D.values());ra=sum(d['total_amount'] for d in D.values())
R=dict(de=de,ate=ate,gasto=round(c,2),receita_ads=round(ra,2),faturamento=round(fat,2),pedidos=n,acos=round(c/ra*100,1) if ra else None,tacos=round(c/fat*100,1) if fat else None,ads=D,vendas=V)
json.dump(R,open(f'/home/user/eletricista-barueri/entregas/tacos-3dias-2512/medida_{de}_{ate}.json','w'));print({k:v for k,v in R.items() if k not in('ads','vendas')},'ativos',sum(d['status']=='active' for d in D.values()))
