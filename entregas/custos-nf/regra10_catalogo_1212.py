import sys,os,json
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';sys.path.insert(1,S);os.chdir(S)
from mltok import tok,get
t,u=tok()
cat=json.load(open('plano1212/catalogo_frete.json'))
vis=json.load(open('plano1212/visitas30.json'))
extra={'MLB5551082723':1.69}
out=[]
for x in cat:
    i=x['id'];c=x['custo'] or extra.get(i)
    if not c: out.append(dict(id=i,t=x['t'],sem_custo=True));continue
    it=get(f'/items/{i}?attributes=listing_type_id,category_id,price',t)
    fs='true' if x['fg_venc'] else 'false'
    P=x['venc'] or it['price']
    for _ in range(6):
        fr=get(f"/users/{u}/shipping_options/free?item_id={i}&item_price={P:.2f}&free_shipping={fs}",t)['coverage']['all_country']['list_cost']
        lp=get(f"/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={it['listing_type_id']}&category_id={it['category_id']}",t)
        d=lp.get('sale_fee_details') or {};pct=(d.get('percentage_fee') or 13)/100;fx=d.get('fixed_fee') or 0
        nP=round((fr+c+0.65+0.10*c+fx)/(1-pct-0.04),2)
        if abs(nP-P)<0.01:break
        P=nP
    ganha = x['tipo']=='winning' or (x['venc'] and nP<=x['venc'])
    out.append(dict(id=i,t=x['t'],status=x['tipo'],hoje=it['price'],venc=x['venc'],venc_frete_gratis=x['fg_venc'],custo=c,frete=fr,taxa_pct=pct,preco_min_10pct=nP,da_pra_ganhar=bool(ganha),vis30=vis.get(i)))
json.dump(out,open('plano1212/regra10.json','w'),ensure_ascii=False,indent=1)
v=[o for o in out if not o.get('sem_custo')]
print('catálogos',len(out),'com custo',len(v),'sem custo',len(out)-len(v))
print('já ganhando',sum(o['status']=='winning' for o in v))
pg=[o for o in v if o['status']!='winning' and o['da_pra_ganhar']]
print('perdendo mas DÁ PRA GANHAR com lucro 10% s/ mercadoria:',len(pg))
for o in sorted(pg,key=lambda o:-(o['vis30'] or 0)):print(o['id'],o['t'][:34],'hoje',o['hoje'],'vencedor',o['venc'],'FG' if o['venc_frete_gratis'] else '','custo',o['custo'],'frete',o['frete'],'preço mín',o['preco_min_10pct'],'vis',o['vis30'])
nao=[o for o in v if o['status']!='winning' and not o['da_pra_ganhar']]
print('não dá:',len(nao))
for o in sorted(nao,key=lambda o:-(o['vis30'] or 0))[:12]:print('  ',o['t'][:34],'vencedor',o['venc'],'preço mín',o['preco_min_10pct'],'custo',o['custo'],'vis',o['vis30'])
