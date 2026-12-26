import sys, json
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
G=calc.G
U=3345968017
ids=[]; off=0
while True:
    r=G(f'/users/{U}/items/search?q=steck&limit=50&offset={off}')
    ids+=r.get('results',[])
    tot=r.get('paging',{}).get('total',0); off+=50
    if off>=tot: break
cf={x['id']:x for x in json.load(open(S+'/refaz1212/custo_final_1212.json'))}
for x in cf.values():
    if 'steck' in (x.get('titulo') or '').lower() and x['id'] not in ids: ids.append(x['id'])
print('ids',len(ids))
out=[]
for iid in ids:
    b=G('/items/'+iid)
    if 'err' in b: print('ERRO',iid,b); continue
    at={a.get('id'):a.get('value_name') for a in b.get('attributes') or []}
    pr=G(f"/seller-promotions/items/{iid}?app_version=v2")
    prom=[(p.get('id'),p.get('type'),p.get('status'),p.get('price')) for p in (pr if isinstance(pr,list) else [])]
    out.append(dict(id=iid,titulo=b.get('title'),preco=b.get('price'),status=b.get('status'),est=b.get('available_quantity'),
        lt=b.get('listing_type_id'),cat=b.get('category_id'),fg=(b.get('shipping') or {}).get('free_shipping'),
        up=b.get('user_product_id'),catalogo=b.get('catalog_listing'),sku=at.get('SELLER_SKU'),gtin=at.get('GTIN'),
        modelo=at.get('MODEL'),polos=at.get('POLES_NUMBER'),amp=at.get('AMPERAGE') or at.get('CURRENT'),
        vendidos=b.get('sold_quantity'),promos=prom,custo_nf=(cf.get(iid) or {}).get('custo'),fonte=(cf.get(iid) or {}).get('fonte'),st=(cf.get(iid) or {}).get('st')))
json.dump(out,open(S+'/steck1312/itens.json','w'),ensure_ascii=False,indent=1)
for o in sorted(out,key=lambda o:(o['status'],o['titulo'])):
    if o['status']=='closed': continue
    print(o['id'],o['status'],o['preco'],'est',o['est'],'FG' if o['fg'] else '-','CAT' if o['catalogo'] else 'prop',o['sku'],o['gtin'],o['modelo'],'custo',o['custo_nf'],'vend',o['vendidos'],'|',o['titulo'][:60],'|',[p for p in o['promos'] if p[2]!='candidate'] or '-')
print('fechados',sum(1 for o in out if o['status']=='closed'),'total',len(out))
