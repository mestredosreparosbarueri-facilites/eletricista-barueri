# Paulo 12/12 (entrevista): "Aplique o que for necessário para queimar" (11 no Natal no máximo permitido, com prejuízo);
# 4 sem convite: preço normal no empate; piso 12,51 vale para tudo (CHSALDAO x2 e MDR9079 no Natal para 12,51).
import json, sys, time, requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc, mltok
A='https://api.mercadolibre.com'; H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']}; NAT='P-MLB18407186'
F={o['id']:o for o in json.load(open(S+'refaz1212/fresco_1212.json'))}
R={l['id']:l for l in json.load(open(S+'refaz1212/escala_rel_1212.json'))}
B=['MLB5551044635','MLB8027075766','MLB5588839477','MLB8042085946','MLB8129320742','MLB7790791300','MLB8135363614',
   'MLB8139055478','MLB5612059965','MLB5438244247','MLB8027075780']
SEMCONV={'MLB5551685541':13.67,'MLB8042086116':15.10,'MLB7985509070':12.51,'MLB5378326649':12.51}
CHS={'MLB5653126003':12.51,'MLB8100355296':12.51}
log=[]
def est(i):
    it=requests.get(f'{A}/items/{i}?attributes=id,price,status,listing_type_id,category_id,shipping',headers=H,timeout=30).json()
    pr=requests.get(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30).json(); pr=pr if isinstance(pr,list) else []
    return it,pr,[x.get('id') or x.get('type') for x in pr if x.get('status')=='started'],next((x for x in pr if x.get('id')==NAT),None)
def cnt(i,p,it):
    return calc.conta(p,R[i]['custo'],i,it['listing_type_id'],it['category_id'],bool((it.get('shipping') or {}).get('free_shipping')))
# 1) 11 no Natal no máximo permitido (menor prejuízo possível dentro da oferta)
for i in B:
    f=F[i]; it,pr,ini,nat=est(i); dp=nat and nat.get('max_discounted_price'); c=dp and cnt(i,dp,it)
    reg=dict(acao='Natal queima',id=i,sku=f['sku'],preco_base=it.get('price'),deal_price=dp,lucro_unit=c and c['lucro'],custo=f['custo'],
             estoque_ml=f['est'],desfazer=f'DELETE /seller-promotions/items/{i}?promotion_type=DEAL&promotion_id={NAT}&app_version=v2')
    if it.get('status')!='active' or abs((it.get('price') or 0)-f['preco'])>0.011 or ini or not nat or nat.get('status')!='candidate' or c['lucro_raw']<f['lucro_nat_max']-0.01:
        reg['pulado']=f"status {it.get('status')} preço {it.get('price')} ativa {ini} natal {nat and (nat.get('status'),dp)} lucro {c and c['lucro']}"; log.append(reg); continue
    r=requests.post(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30,json={'promotion_id':NAT,'promotion_type':'DEAL','deal_price':dp})
    reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    log.append(reg); time.sleep(0.3)
# 2) sem convite e 3) CHSALDAO: preço normal
for i,novo in list(SEMCONV.items())+list(CHS.items()):
    it,pr,ini,nat=est(i); c=cnt(i,novo,it)
    antes_ok = abs((it.get('price') or 0)-(F[i]['preco'] if i in F else 12.99))<=0.011
    reg=dict(acao='preço empate' if i in SEMCONV else 'piso 12,51',id=i,sku=R[i]['sku'],antes=it.get('price'),novo=novo,lucro_novo=c['lucro'],
             margem_nova=c['margem_merc'],custo=R[i]['custo'],desfazer=f"PUT /items/{i} price={it.get('price')}")
    if it.get('status')!='active' or not antes_ok or ini or c['lucro_raw']<-1e-9:
        reg['pulado']=f"status {it.get('status')} preço {it.get('price')} ativa {ini} lucro {c['lucro']}"; log.append(reg); continue
    r=requests.put(f'{A}/items/{i}',headers=H,json={'price':novo},timeout=30); reg['http']=r.status_code
    if r.status_code>=300: reg['erro']=r.text[:250]
    log.append(reg); time.sleep(0.3)
# 3b) MDR9079 MLB5611819887: oferta Natal de 12,99 para 12,51 (tira e põe de novo; se falhar, volta 12,99)
i='MLB5611819887'; it,pr,ini,nat=est(i); c=cnt(i,12.51,it)
reg=dict(acao='Natal piso 12,51',id=i,sku='MDR9079',preco_base=it.get('price'),deal_antes=nat and nat.get('price'),deal_price=12.51,lucro_unit=c['lucro'],custo=R[i]['custo'])
if nat and nat.get('status')=='pending' and abs((nat.get('price') or 0)-12.99)<0.011 and c['lucro_raw']>=0 and not ini:
    d=requests.delete(f'{A}/seller-promotions/items/{i}?promotion_type=DEAL&promotion_id={NAT}&app_version=v2',headers=H,timeout=30); reg['http_del']=d.status_code
    tent=[]
    for p in (12.51,12.51,12.99):
        time.sleep(4)
        r=requests.post(f'{A}/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30,json={'promotion_id':NAT,'promotion_type':'DEAL','deal_price':p})
        tent.append((p,r.status_code,r.text[:120] if r.status_code>=300 else ''))
        if r.status_code<300: reg['deal_price']=p; break
    reg['tentativas']=tent
else: reg['pulado']=f"natal {nat and (nat.get('status'),nat.get('price'))} ativa {ini} lucro {c['lucro']}"
log.append(reg)
time.sleep(5)
for reg in log:
    if 'pulado' in reg or reg.get('erro'): continue
    it,pr,ini,nat=est(reg['id'])
    if reg['acao'] in ('preço empate','piso 12,51'):
        reg['preco_conferido']=it.get('price'); reg['ok']=abs((it.get('price') or 0)-reg['novo'])<0.011
    else:
        reg['natal_depois']=nat and dict(status=nat.get('status'),price=nat.get('price'))
        reg['ok']=bool(nat and nat.get('status') in ('pending','started') and abs((nat.get('price') or 0)-reg['deal_price'])<0.011)
json.dump(log,open(E+'log_queima_piso_1212.json','w'),ensure_ascii=False,indent=1)
print('itens',len(log),'ok',sum(1 for r in log if r.get('ok')),'pulados',sum(1 for r in log if 'pulado' in r),'erros',sum(1 for r in log if r.get('erro')))
for r in log: print(r['acao'],r['id'],r['sku'],r.get('antes',r.get('preco_base')),'->',r.get('novo',r.get('deal_price')),'lucro',r.get('lucro_novo',r.get('lucro_unit')),r.get('http',r.get('tentativas')),r.get('preco_conferido',r.get('natal_depois')),r.get('pulado') or r.get('erro') or '')
