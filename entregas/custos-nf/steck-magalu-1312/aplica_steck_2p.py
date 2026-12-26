# Paulo 13/12/2026 "Deixe tudo com 5": Steck 2P a 5% na base nova (mercadoria + imposto + embalagem). Backup, PUT, GET, log.
import json, sys, time, requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc, mltok
t,_=mltok.tok(); calc.TOK['t']=t
A='https://api.mercadolibre.com'; H={'Authorization':'Bearer '+t}
P=[('MLB8079285964','2P 20A',54.89,33.85,19.90,'PROVISÓRIO: pedido Magalu R$ 99,50 / 5 (print do Paulo 13/12), sem NF'),
   ('MLB5634653623','2P 32A',33.63,33.74,19.91,'NF 5832529 Martins 24/11/2026'),
   ('MLB8079286000','2P 40A',33.20,33.31,19.47,'NF 5832529 Martins 24/11/2026'),
   ('MLB5634676291','2P 63A',33.61,33.73,19.90,'NF 5832529 Martins 24/11/2026')]
log=[]
for i,mod,antes,novo,C,fonte in P:
    it=calc.G(f'/items/{i}?attributes=id,price,status,listing_type_id,category_id,shipping')
    pr=calc.G(f'/seller-promotions/items/{i}?app_version=v2'); pr=pr if isinstance(pr,list) else []
    viva=[x.get('id') or x.get('type') for x in pr if x.get('status') in ('started','pending')]
    fg=bool((it.get('shipping') or {}).get('free_shipping'))
    c=calc.conta(novo,C,i,it['listing_type_id'],it['category_id'],fg)
    reg=dict(id=i,modelo=mod,antes=it.get('price'),novo=novo,custo=C,fonte_custo=fonte,lucro=c['lucro'],base_margem=c['base_margem'],
             margem=c['margem'],tarifa=c['tarifa'],frete=c['frete'],imposto=c['imposto'],etiqueta=c['etiqueta'],
             regra='Paulo 13/12: 5% sobre mercadoria+imposto+embalagem',desfazer=f'PUT /items/{i} {{"price": {it.get("price")}}}')
    if it.get('status')!='active' or abs((it.get('price') or 0)-antes)>0.011 or viva or c['margem']<5.0:
        reg['pulado']=f"status {it.get('status')} preço {it.get('price')} promo {viva} margem {c['margem']}"; log.append(reg); continue
    r=requests.put(f'{A}/items/{i}',headers=H,json={'price':novo},timeout=30); reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    time.sleep(1.0)
    g=calc.G(f'/items/{i}?attributes=id,price,status'); reg['preco_conferido']=g.get('price'); reg['status_conferido']=g.get('status')
    reg['ok']=abs((g.get('price') or 0)-novo)<0.005 and g.get('status')=='active'
    log.append(reg)
json.dump(log,open(E+'log_steck_5pct_1312.json','w'),ensure_ascii=False,indent=1)
for r in log: print(r['id'],r['modelo'],r['antes'],'->',r['novo'],'http',r.get('http'),'conferido',r.get('preco_conferido'),r.get('status_conferido'),'ok',r.get('ok'),'lucro',r['lucro'],'margem',r['margem'],r.get('pulado',''),r.get('erro',''))
