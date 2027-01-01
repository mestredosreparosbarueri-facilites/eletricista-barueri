import json,collections,datetime as dt
D='diag1112/'
it=json.load(open(D+'items.json'));cu=json.load(open(D+'custos.json'));r=json.load(open(D+'completa.json'))
ln=json.load(open(D+'linhas60.json'));fp=json.load(open(D+'fp_stock.json'))
fpq={}
for f in fp:
    if f.get('sku'): fpq[f['sku'].strip()]=f.get('quantity')
now=dt.datetime(2026,12,11,23,59)
u60=collections.Counter();u30=collections.Counter();up=collections.Counter()
for l in ln:
    d=dt.datetime.fromisoformat(l['d'][:19]);u60[l['id']]+=l['qty']
    if (now-d).days<30: u30[l['id']]+=l['qty']
    else: up[l['id']]+=l['qty']
# E estoque
est=[]
for i,x in it.items():
    c=cu[i]['custo'];v=u60[i]/60
    q_fp=fpq.get((x.get('sku') or '').strip())
    cob=round(x['stock']/v) if v>0 else None
    est.append({'id':i,'sku':x.get('sku'),'titulo':x['title'][:55],'estoque_ml':x['stock'],'estoque_fp':q_fp,'u60':u60[i],'cobertura_dias':cob,
      'valor_parado':round(x['stock']*c,2) if (c is not None and u60[i]==0 and q_fp is not None) else None,'custo':c,'cstat':cu[i]['status']})
json.dump(est,open(D+'estoque.json','w'),ensure_ascii=False)
sem_sku=sum(1 for e in est if not e['sku']); sem_fp=sum(1 for e in est if e['sku'] and e['estoque_fp'] is None)
div=[e for e in est if e['estoque_fp'] is not None and e['estoque_fp']!=e['estoque_ml']]
parado=[e for e in est if e['u60']==0]
vp=sum(min(e['estoque_ml'],e['estoque_fp'] or 0)*e['custo'] for e in parado if e['custo'] is not None and e['estoque_fp'] is not None)
rupt=[e for e in est if e['cobertura_dias'] is not None and e['cobertura_dias']<30]
print('E: sem sku',sem_sku,'sku sem FP',sem_fp,'divergencia ML x FP',len(div),'parados60',len(parado),'valor parado (min ML,FP x custo, so custo conhecido)',round(vp,2))
print('ruptura <30d',[(e['id'],e['titulo'][:30],e['estoque_ml'],e['estoque_fp'],e['u60'],e['cobertura_dias']) for e in rupt])
print('div exemplos',[(e['sku'],e['estoque_ml'],e['estoque_fp']) for e in div[:12]])
# C sinaleiro por anuncio no preco efetivo
cores=collections.Counter()
def cor(p): return None if p is None else 'VERMELHO' if p<10 else 'LARANJA' if p<15 else 'AMARELO' if p<20 else 'VERDE'
for x in r.values(): cores[cor(x['pct']) or 'INCOMPLETA']+=1
print('C cores (279, preco efetivo, frete list_cost, fee API):',dict(cores))
# A2 catalogo
cat=[x for x in r.values() if it[x['id']]['catalog']]
disp=[x for x in cat if it[x['id']]['ptw_status']=='competing']
ok=[(x['id'],x['produto_nome'][:40],it[x['id']]['ptw'],x.get('pct_ptw'),x['paginas_parecidas']) for x in disp if (x.get('pct_ptw') or -99)>=10]
sus=[(x['id'],x['produto_nome'][:40],it[x['id']]['ptw'],cu[x['id']]['custo']) for x in disp if cu[x['id']]['custo'] and it[x['id']]['ptw'] and it[x['id']]['ptw']<cu[x['id']]['custo']]
print('A2 competing',len(disp),'ptw>=10%',len(ok),ok);print('ptw abaixo do custo (suspeito)',len(sus))
# F IOC
def ioc(i):
    x=it[i];rr=r[i];d={};aus=[]
    p=rr['pct'];d['margem']=None if p is None else 0 if p<10 else 10 if p<15 else 17 if p<20 else 25
    u=u60[i];d['demanda']=0 if u==0 else 5 if u<3 else 10 if u<10 else 15 if u<30 else 20
    if u>=3: d['tendencia']=15 if u30[i]>up[i] else 8 if u30[i]==up[i] else 3
    else: d['tendencia']=None
    if not x['catalog']: d['competicao']=10
    elif x['ptw_status'] in('winning','sharing_first_place'): d['competicao']=15
    elif (rr.get('pct_ptw') or -99)>=10: d['competicao']=10
    else: d['competicao']=3
    fq=fpq.get((x.get('sku') or '').strip())
    d['estoque']=10 if x['stock']>0 and fq else 5 if x['stock']>0 else 0
    d['kit']=None;d['esforco']=None
    aus=[k for k,v in d.items() if v is None];s=sum(v for v in d.values() if v is not None)
    c=cor(p);trava={'VERMELHO':'sem escala/compra: corrigir preço/custo','LARANJA':'proteger margem','AMARELO':'melhorar preço/mix','VERDE':'teste de demanda limitado' if u==0 else 'avaliar escala'}.get(c,'custo ausente: só corrigir dado')
    return {'id':i,'titulo':x['title'][:50],'ioc_parcial':s,'max_possivel':100-sum({'margem':25,'tendencia':15,'kit':10,'esforco':5}[k] for k in aus),'dims':d,'ausentes':aus,'sinaleiro':c or 'INCOMPLETA','trava':trava,'u60':u,'pct':p}
I=sorted([ioc(i) for i in it],key=lambda z:-z['ioc_parcial'])
json.dump(I,open(D+'ioc.json','w'),ensure_ascii=False)
for z in I[:15]: print(z['ioc_parcial'],'/',z['max_possivel'],z['sinaleiro'],z['pct'],z['u60'],z['titulo'],z['trava'])
