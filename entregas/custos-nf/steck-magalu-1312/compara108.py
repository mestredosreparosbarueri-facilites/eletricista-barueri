# Só leitura: comparação preço atual x preço de 5% (base nova: mercadoria + imposto + embalagem) dos 108 anúncios da escala.
import sys,json
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
old=json.load(open(S+'/steck1312/escala_base_nova.json'))
at=[r for r in old if r['status']=='active' and r.get('p5')]
mud={r['id'] for r in at if r['preco_log'] and abs(r['preco_log']-r['preco'])>0.004}
sel=[r for r in at if not r['promo'] and r['id'] not in mud and not r['steck'] and r['p5']['preco']>r['preco']+0.004]
cf={x['id']:x for x in json.load(open(S+'/refaz1212/custo_final_1212.json'))}
def um(r0):
    iid=r0['id']
    it=calc.G(f'/items/{iid}?attributes=id,title,price,status,listing_type_id,category_id,shipping,catalog_listing,sold_quantity,available_quantity')
    sp=calc.G(f'/items/{iid}/sale_price?context=channel_marketplace')
    promo=((sp or {}).get('metadata') or {}).get('promotion_type') if isinstance(sp,dict) else None
    C=cf[iid]['custo']; fg=bool((it.get('shipping') or {}).get('free_shipping'))
    h=calc.conta(it['price'],C,iid,it['listing_type_id'],it['category_id'],fg)
    calc.ALVO=0.05; p=calc.preco_alvo(C,iid,it['listing_type_id'],it['category_id'],fg)
    return dict(id=iid,sku=r0['sku'],titulo=it.get('title'),status=it.get('status'),catalogo=bool(it.get('catalog_listing')),promo=promo,
        vendidos=it.get('sold_quantity'),estoque=it.get('available_quantity'),custo=C,fonte=cf[iid].get('fonte'),st=cf[iid].get('st'),
        preco=it['price'],lucro=h['lucro'],margem=h['margem'],p5=p['preco'],lucro5=p['lucro'],margem5=p['margem'],
        tarifa5=p['tarifa'],frete5=p['frete'],fg5=p['frete_gratis'],dif=round(p['preco']-it['price'],2))
with ThreadPoolExecutor(4) as ex: out=list(ex.map(um,sel))
out.sort(key=lambda r:-r['dif'])
json.dump(out,open(S+'/steck1312/compara108.json','w'),ensure_ascii=False,indent=1)
print(len(out),'| ativos',sum(r['status']=='active' for r in out),'| em promoção agora',[r['id'] for r in out if r['promo']],'| catálogo',sum(r['catalogo'] for r in out))
print('soma do aumento',round(sum(r['dif'] for r in out),2),'| médio',round(sum(r['dif'] for r in out)/len(out),3),'| min',min(r['dif'] for r in out),'máx',max(r['dif'] for r in out))
print('margem atual min',min(r['margem'] for r in out),'máx',max(r['margem'] for r in out),'| margem 5% min',min(r['margem5'] for r in out))
print('custo sem NOTA:',[(r['sku'],r['st']) for r in out if r['st']!='NOTA'][:20])
print('vendidos total>0:',sum(1 for r in out if (r['vendidos'] or 0)>0))
