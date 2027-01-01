# Liquidação (ordem do Paulo 12/12: "os 55 sem chance precisam ser eliminados, devagar em promoções, no zero a zero").
# Só o grupo A: entra na oferta Natal (P-MLB18407186, 13/12 a 24/12) no preço de empate (lucro >= 0 pela conta da API),
# respeitando o piso de R$12,99, sem cupom/promoção ativa. Desfazer: DELETE da promoção (comando no log).
import json, sys, time, requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0,S); import mltok
A='https://api.mercadolibre.com'; H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']}; NAT='P-MLB18407186'
L=[o for o in json.load(open(S+'refaz1212/liquida_1212.json')) if o['grupo'].startswith('A:')]
log=[]
for o in L:
    i=o['id']; dp=round(o['preco_promo'],2)
    it=requests.get(f'{A}/items/{i}?attributes=id,price,status',headers=H,timeout=30).json()
    pr=requests.get(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30).json()
    pr=pr if isinstance(pr,list) else []
    nat=next((x for x in pr if x.get('id')==NAT),None); ini=[x.get('id') or x.get('type') for x in pr if x.get('status')=='started']
    reg=dict(id=i,sku=o['sku'],preco_base=it.get('price'),deal_price=dp,lucro_unit=o['lucro_promo'],custo=o['custo'],
             natal_min=nat and nat.get('min_discounted_price'),natal_max=nat and nat.get('max_discounted_price'),
             desfazer=f'DELETE /seller-promotions/items/{i}?promotion_type=DEAL&promotion_id={NAT}&app_version=v2')
    if (it.get('status')!='active' or abs((it.get('price') or 0)-o['preco_agora'])>0.011 or ini or not nat
        or nat.get('status')!='candidate' or not (nat['min_discounted_price']-1e-9<=dp<=nat['max_discounted_price']+1e-9)):
        reg['pulado']=f"mudou desde a conta: status {it.get('status')} preço {it.get('price')} ativa {ini} natal {nat and nat.get('status')}"
        log.append(reg); continue
    r=requests.post(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30,
                    json={'promotion_id':NAT,'promotion_type':'DEAL','deal_price':dp})
    reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    log.append(reg); time.sleep(0.3)
time.sleep(5)
for reg in log:
    if 'pulado' in reg: continue
    pr=requests.get(f"{A}/seller-promotions/items/{reg['id']}?app_version=v2",headers=H,timeout=30).json()
    nat=next((x for x in pr if x.get('id')==NAT),None) if isinstance(pr,list) else None
    reg['natal_depois']=nat and dict(status=nat.get('status'),price=nat.get('price'))
    reg['ok']=bool(nat and nat.get('status') in ('pending','started','programmed','active') and abs((nat.get('price') or 0)-reg['deal_price'])<0.011)
json.dump(log,open(E+'log_natal_liquidacao_1212.json','w'),ensure_ascii=False,indent=1)
print('grupo A',len(L),'ok',sum(1 for r in log if r.get('ok')),'pulados',sum(1 for r in log if 'pulado' in r),'erros',sum(1 for r in log if r.get('erro')))
for r in log: print(r['id'],r['sku'],r['preco_base'],'->',r['deal_price'],r.get('http'),r.get('natal_depois'),r.get('pulado') or r.get('erro') or '')
