# Só leitura: anúncios da escala de 12/12 (5% sobre a mercadoria) recalculados na base nova (Paulo 13/12).
import sys,json
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
E='/home/user/eletricista-barueri/entregas/custos-nf/'
ids={}
for x in json.load(open(E+'log_precos_escala_1212.json')):
    if x.get('ok'): ids[x['id']]=('escala',x.get('sku'),x.get('novo'))
for x in json.load(open(E+'log_pos_cupom_1212.json')):
    if x.get('ok') and 'preço' in (x.get('acao') or ''): ids[x['id']]=('pos_cupom',x.get('sku'),x.get('novo'))
for k,x in json.load(open(E+'log_mdr9079_pos1212.json')).items() if isinstance(json.load(open(E+'log_mdr9079_pos1212.json')),dict) else []:
    if isinstance(x,dict) and x.get('gravado'): ids[x['id']]=('mdr9079',x.get('sku'),x.get('novo'))
STECK={'MLB8079285964','MLB5634653623','MLB8079286000','MLB5634676291','MLB8072209102','MLB8072209136','MLB8129320764','MLB5652764131'}
cf={x['id']:x for x in json.load(open(S+'/refaz1212/custo_final_1212.json'))}
def um(iid):
    fonte,sku,novo=ids[iid]
    it=calc.G(f'/items/{iid}?attributes=id,title,price,status,listing_type_id,category_id,shipping,catalog_listing')
    sp=calc.G(f'/items/{iid}/sale_price?context=channel_marketplace')
    pv=(sp or {}).get('amount') if isinstance(sp,dict) else None
    promo=((sp or {}).get('metadata') or {}).get('promotion_type') if isinstance(sp,dict) else None
    C=(cf.get(iid) or {}).get('custo')
    r=dict(id=iid,sku=sku,fonte=fonte,preco_log=novo,titulo=it.get('title'),status=it.get('status'),preco=it.get('price'),venda=pv,promo=promo,
           catalogo=it.get('catalog_listing'),fg=(it.get('shipping') or {}).get('free_shipping'),custo=C,st=(cf.get(iid) or {}).get('st'),steck=iid in STECK)
    if C and it.get('status')=='active':
        r['hoje']=calc.conta(it['price'],C,iid,it['listing_type_id'],it['category_id'],r['fg'])
        calc.ALVO=0.05
        r['p5']=calc.preco_alvo(C,iid,it['listing_type_id'],it['category_id'],r['fg'])
    return r
with ThreadPoolExecutor(4) as ex: out=list(ex.map(um,list(ids)))
json.dump(out,open(S+'/steck1312/escala_base_nova.json','w'),ensure_ascii=False,indent=1)
at=[r for r in out if r['status']=='active' and r.get('p5')]
print('total nos logs',len(out),'| ativos com custo',len(at),'| não ativos',sum(1 for r in out if r['status']!='active'),'| sem custo/sem p5',sum(1 for r in out if r['status']=='active' and not r.get('p5')))
sobe=[r for r in at if r['p5']['preco']>r['preco']+0.004]; desce=[r for r in at if r['p5']['preco']<r['preco']-0.004]; igual=[r for r in at if abs(r['p5']['preco']-r['preco'])<=0.004]
print('sobe',len(sobe),'desce',len(desce),'igual',len(igual))
print('em promoção agora:',sum(1 for r in at if r['promo']),[ (r['id'],r['promo'],r['venda']) for r in at if r['promo']][:12])
print('preço mudou desde o log:',[(r['id'],r['preco_log'],r['preco']) for r in at if r['preco_log'] and abs(r['preco_log']-r['preco'])>0.004][:20])
d=[round(r['p5']['preco']-r['preco'],2) for r in sobe]
if d: print('aumento: min',min(d),'máx',max(d),'médio',round(sum(d)/len(d),2))
print('desce:',[(r['id'],r['sku'],r['preco'],r['p5']['preco'],r['hoje']['margem']) for r in desce][:20])
