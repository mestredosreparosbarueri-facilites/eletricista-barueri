# Liquidação dos 55 "CATÁLOGO SEM CHANCE" (ordem Paulo 12/12: eliminar devagar em promoções, empate ou perda pequena). SÓ LEITURA.
import json, sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc
NATAL='P-MLB18407186'; PISO=12.99
R=[l for l in json.load(open(S+'refaz1212/escala_rel_1212.json')) if l['grupo'].startswith('CATÁLOGO SEM CHANCE')]
def um(l):
    i=l['id']; C=l['custo']
    it=calc.G(f'/items/{i}?attributes=id,price,status,available_quantity,listing_type_id,category_id,shipping,catalog_listing')
    pr=calc.G(f'/seller-promotions/items/{i}?app_version=v2')
    pr=pr if isinstance(pr,list) else []
    fg=bool((it.get('shipping') or {}).get('free_shipping')); lt,cat,p=it['listing_type_id'],it['category_id'],it['price']
    nat=next((x for x in pr if x.get('id')==NATAL),None)
    pd=next((x for x in pr if x.get('type')=='PRICE_DISCOUNT'),None)
    ini=[f"{x.get('type')} {x.get('name') or x.get('id')}" for x in pr if x.get('status')=='started']
    o=dict(id=i,sku=l['sku'],titulo=l['titulo'][:60],custo=C,vendas30=l['vendas30'],visitas30=l['visitas30'],
           preco_agora=p,preco_conta=l['preco_hoje'],status=it.get('status'),estoque_ml=it.get('available_quantity'),
           fg=fg,p0=l['p0'],ptw=l['ptw'],preco_vencedor=l['preco_vencedor'],promo_ativa=ini,
           natal_status=nat and nat.get('status'),natal_min=nat and nat.get('min_discounted_price'),natal_max=nat and nat.get('max_discounted_price'),
           pd_status=pd and pd.get('status'),pd_min=pd and pd.get('min_discounted_price'),pd_max=pd and pd.get('max_discounted_price'))
    o['lucro_agora']=calc.conta(p,C,i,lt,cat,fg)['lucro']
    c0=calc.conta(l['p0'],C,i,lt,cat,fg); o['lucro_p0']=c0['lucro_raw']
    pdl=max(l['p0'],PISO); o['preco_promo']=round(pdl,2); cp=calc.conta(pdl,C,i,lt,cat,fg)
    o.update(lucro_promo=cp['lucro'],tarifa_promo=cp['tarifa'],frete_promo=cp['frete'],fixa_promo=cp['tarifa_fixa'])
    if nat and nat.get('max_discounted_price'):
        cm=calc.conta(nat['max_discounted_price'],C,i,lt,cat,fg); o['lucro_no_max_natal']=cm['lucro']
    if l['vendas30']>0: g='MANTER (VENDE MESMO SEM GANHAR)'
    elif o['status']!='active': g='NÃO ATIVO AGORA'
    elif ini: g='TEM PROMOÇÃO/CUPOM ATIVO (SEGURAR)'
    elif not nat or nat.get('status')!='candidate': g='SEM CONVITE DO NATAL'
    elif pdl<=nat['max_discounted_price']+1e-9 and pdl>=nat['min_discounted_price']-1e-9: g='A: NATAL NO EMPATE OU MELHOR (PISO 12,99)'
    elif l['p0']<=nat['max_discounted_price']+1e-9: g='A2: SÓ ENTRA ABAIXO DO PISO 12,99'
    else: g='B: NATAL SÓ COM PREJUÍZO'
    o['grupo']=g; return o
with ThreadPoolExecutor(4) as ex: out=list(ex.map(um,R))
json.dump(out,open(S+'refaz1212/liquida_1212.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(o['grupo'] for o in out))
for g in sorted(set(o['grupo'] for o in out)):
    print('\n==',g)
    for o in sorted([x for x in out if x['grupo']==g],key=lambda x:x['sku']):
        print(f"{o['id']} {o['sku']:<14} agora {o['preco_agora']:>7} (conta {o['preco_conta']}) lucro_agora {o['lucro_agora']:>6} p0 {o['p0']:>7} promo {o['preco_promo']:>7} lucro_promo {o['lucro_promo']:>6} natal_max {o['natal_max']} lucro_max {o.get('lucro_no_max_natal')} est {o['estoque_ml']} vis {o['visitas30']} vend {o['vendas30']} custo {o['custo']} ativa {o['promo_ativa']}")
