# Depois da retirada dos cupons (Paulo aprovou): (1) preço de 5% nos 14 próprios que estavam presos pelo cupom
# (piso 12,99 respeitado); (2) 3 liquidados entram no Natal no empate. Confere tudo pela API depois.
import json, sys, time, requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc, mltok
A='https://api.mercadolibre.com'; H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']}; NAT='P-MLB18407186'; PISO=12.99
R={l['id']:l for l in json.load(open(S+'refaz1212/escala_rel_1212.json'))}
PRECO=['MLB5372140791','MLB7796737740','MLB8069907864','MLB5626022511','MLB5626022387','MLB8072209136','MLB8072209120',
       'MLB8079286006','MLB8079286000','MLB5634712157','MLB5634653587','MLB5634653623','MLB5653126003','MLB8100355296']
NATAL=['MLB7790689746','MLB5679175665','MLB5652764131']
log=[]
def estado(i):
    it=requests.get(f'{A}/items/{i}?attributes=id,price,status,listing_type_id,category_id,shipping',headers=H,timeout=30).json()
    pr=requests.get(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30).json(); pr=pr if isinstance(pr,list) else []
    return it,pr,[x.get('id') or x.get('type') for x in pr if x.get('status')=='started']
for i in PRECO:
    l=R[i]; it,pr,ini=estado(i); novo=round(max(l['preco_proposto'],PISO),2)
    fg=bool((it.get('shipping') or {}).get('free_shipping'))
    c=calc.conta(novo,l['custo'],i,it['listing_type_id'],it['category_id'],fg)
    reg=dict(acao='preço 5%',id=i,sku=l['sku'],antes=it.get('price'),novo=novo,lucro_novo=c['lucro'],margem_nova=c['margem_merc'],
             tarifa=c['tarifa'],frete=c['frete'],custo=l['custo'],desfazer=f"PUT /items/{i} price={it.get('price')}")
    if it.get('status')!='active' or abs((it.get('price') or 0)-l['preco_hoje'])>0.011 or ini or c['lucro_raw']<0.05*l['custo']-1e-9:
        reg['pulado']=f"status {it.get('status')} preço {it.get('price')} ativa {ini} margem {c['margem_merc']}"; log.append(reg); continue
    r=requests.put(f'{A}/items/{i}',headers=H,json={'price':novo},timeout=30); reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    log.append(reg); time.sleep(0.3)
for i in NATAL:
    l=R[i]; it,pr,ini=estado(i); nat=next((x for x in pr if x.get('id')==NAT),None); dp=round(max(l['p0'],PISO),2)
    fg=bool((it.get('shipping') or {}).get('free_shipping'))
    c=calc.conta(dp,l['custo'],i,it['listing_type_id'],it['category_id'],fg)
    reg=dict(acao='Natal empate',id=i,sku=l['sku'],preco_base=it.get('price'),deal_price=dp,lucro_unit=c['lucro'],custo=l['custo'],
             natal_min=nat and nat.get('min_discounted_price'),natal_max=nat and nat.get('max_discounted_price'),
             desfazer=f'DELETE /seller-promotions/items/{i}?promotion_type=DEAL&promotion_id={NAT}&app_version=v2')
    if (it.get('status')!='active' or ini or not nat or nat.get('status')!='candidate' or c['lucro_raw']<-1e-9
        or not (nat['min_discounted_price']-1e-9<=dp<=nat['max_discounted_price']+1e-9)):
        reg['pulado']=f"status {it.get('status')} ativa {ini} natal {nat and nat.get('status')} lucro {c['lucro']}"; log.append(reg); continue
    r=requests.post(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30,json={'promotion_id':NAT,'promotion_type':'DEAL','deal_price':dp})
    reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    log.append(reg); time.sleep(0.3)
time.sleep(5)
for reg in log:
    if 'pulado' in reg or reg.get('erro'): continue
    it,pr,ini=estado(reg['id'])
    if reg['acao']=='preço 5%':
        reg['preco_conferido']=it.get('price'); reg['ok']=abs((it.get('price') or 0)-reg['novo'])<0.011
    else:
        nat=next((x for x in pr if x.get('id')==NAT),None); reg['natal_depois']=nat and dict(status=nat.get('status'),price=nat.get('price'))
        reg['ok']=bool(nat and nat.get('status') in ('pending','started') and abs((nat.get('price') or 0)-reg['deal_price'])<0.011)
json.dump(log,open(E+'log_pos_cupom_1212.json','w'),ensure_ascii=False,indent=1)
print('itens',len(log),'ok',sum(1 for r in log if r.get('ok')),'pulados',sum(1 for r in log if 'pulado' in r),'erros',sum(1 for r in log if r.get('erro')))
for r in log: print(r['acao'],r['id'],r['sku'],r.get('antes',r.get('preco_base')),'->',r.get('novo',r.get('deal_price')),'lucro',r.get('lucro_novo',r.get('lucro_unit')),'marg',r.get('margem_nova',''),r.get('http'),r.get('preco_conferido',r.get('natal_depois')),r.get('pulado') or r.get('erro') or '')
