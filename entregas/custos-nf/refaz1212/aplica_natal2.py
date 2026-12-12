# Paulo 12/12 "Vamos aplicar": Natal para MDR031/MDR058/MDR9078 (perda <= R$0,14/un aprovada) e MDR035 a 39,89 (13,6%);
# MDR004 MLB7790840900 entrou no empate (máximo do Natal subiu). Confere pela API.
import json, sys, time, requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc, mltok
A='https://api.mercadolibre.com'; H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']}; NAT='P-MLB18407186'
F={o['id']:o for o in json.load(open(S+'refaz1212/fresco_1212.json'))}
# id: (preço da oferta, lucro mínimo aceito por unidade)
PLANO={'MLB5556462627':(20.78,-0.04),'MLB5549935975':(108.74,-0.12),'MLB5679175519':(20.78,-0.14),
       'MLB5551044139':(39.89,3.09),'MLB7790840900':(23.34,0.0)}
log=[]
for i,(dp,lmin) in PLANO.items():
    f=F[i]
    it=requests.get(f'{A}/items/{i}?attributes=id,price,status,listing_type_id,category_id,shipping',headers=H,timeout=30).json()
    pr=requests.get(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30).json(); pr=pr if isinstance(pr,list) else []
    nat=next((x for x in pr if x.get('id')==NAT),None); ini=[x.get('id') or x.get('type') for x in pr if x.get('status')=='started']
    fg=bool((it.get('shipping') or {}).get('free_shipping'))
    c=calc.conta(dp,f['custo'],i,it['listing_type_id'],it['category_id'],fg)
    reg=dict(id=i,sku=f['sku'],preco_base=it.get('price'),deal_price=dp,lucro_unit=c['lucro'],margem=c['margem_merc'],custo=f['custo'],
             natal_min=nat and nat.get('min_discounted_price'),natal_max=nat and nat.get('max_discounted_price'),
             desfazer=f'DELETE /seller-promotions/items/{i}?promotion_type=DEAL&promotion_id={NAT}&app_version=v2')
    if (it.get('status')!='active' or abs((it.get('price') or 0)-f['preco'])>0.011 or ini or not nat or nat.get('status')!='candidate'
        or not (nat['min_discounted_price']-1e-9<=dp<=nat['max_discounted_price']+1e-9) or c['lucro_raw']<lmin-0.005):
        reg['pulado']=f"status {it.get('status')} preço {it.get('price')} ativa {ini} natal {nat and (nat.get('status'),nat.get('max_discounted_price'))} lucro {c['lucro']}"
        log.append(reg); continue
    r=requests.post(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30,json={'promotion_id':NAT,'promotion_type':'DEAL','deal_price':dp})
    reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    log.append(reg); time.sleep(0.3)
time.sleep(5)
for reg in log:
    if 'pulado' in reg or reg.get('erro'): continue
    pr=requests.get(f"{A}/seller-promotions/items/{reg['id']}?app_version=v2",headers=H,timeout=30).json()
    nat=next((x for x in pr if x.get('id')==NAT),None) if isinstance(pr,list) else None
    reg['natal_depois']=nat and dict(status=nat.get('status'),price=nat.get('price'))
    reg['ok']=bool(nat and nat.get('status') in ('pending','started') and abs((nat.get('price') or 0)-reg['deal_price'])<0.011)
json.dump(log,open(E+'log_natal_lote2_1212.json','w'),ensure_ascii=False,indent=1)
print('itens',len(log),'ok',sum(1 for r in log if r.get('ok')),'pulados',sum(1 for r in log if 'pulado' in r),'erros',sum(1 for r in log if r.get('erro')))
for r in log: print(r['id'],r['sku'],r['preco_base'],'->',r['deal_price'],'lucro',r['lucro_unit'],'marg',r['margem'],r.get('http'),r.get('natal_depois'),r.get('pulado') or r.get('erro') or '')
