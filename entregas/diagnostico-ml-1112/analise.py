import json,datetime
from collections import defaultdict,Counter
D='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/diag1112/'
it=json.load(open(D+'items.json')); od=json.load(open(D+'orders60.json')); cu=json.load(open(D+'custos.json'))
now=datetime.datetime.now(datetime.UTC); d30=(now-datetime.timedelta(days=30)).isoformat()
ok=[o for o in od if o['status'] not in ('cancelled',)]
print('pedidos60',len(od),'validos',len(ok),'cancelados',len(od)-len(ok))
# economia por linha
lines=[]
for o in ok:
    rev_o=sum(l['unit']*l['qty'] for l in o['items'])
    for l in o['items']:
        rev=l['unit']*l['qty']; share=rev/rev_o if rev_o else 1
        c=cu.get(l['id'],{}); cost=c.get('custo')
        ship=(o['ship_cost'] or 0)*share
        fee=(l['fee'] or 0)*l['qty']
        mc=None if cost is None else rev-cost*l['qty']-0.04*rev-fee-ship-0.65*share
        lines.append({'o':o['id'],'d':o['date'],'id':l['id'],'sku':l['sku'],'qty':l['qty'],'rev':rev,'fee':fee,'feepct':round(fee/rev*100,1) if rev else None,'ship':round(ship,2),'ship_known':o['ship_cost'] is not None,'pack_rateio':bool(o['pack']) and len(o['items'])>1 or bool(o['pack']),'cost':cost,'cstat':c.get('status','AUSENTE'),'mc':None if mc is None else round(mc,2)})
json.dump(lines,open(D+'linhas60.json','w'),ensure_ascii=False)
# por anuncio
A=defaultdict(lambda:{'u60':0,'r60':0,'mc60':0,'mc_inc':False,'u30':0,'r30':0,'mc30':0})
for l in lines:
    a=A[l['id']]; a['u60']+=l['qty']; a['r60']+=l['rev']
    if l['mc'] is None: a['mc_inc']=True
    else: a['mc60']+=l['mc']
    if l['d']>=d30: a['u30']+=l['qty']; a['r30']+=l['rev']; a['mc30']+=(l['mc'] or 0)
# A2 energia x retorno (30d)
grp=defaultdict(lambda:Counter())
for i,x in it.items():
    g='CATÁLOGO' if x['catalog'] else 'PRÓPRIO'; a=A.get(i,{})
    for k,v in (('anuncios',1),('visitas30',x.get('visits30') or 0),('unid30',a.get('u30',0)),('receita30',a.get('r30',0)),('mc30',a.get('mc30',0)),('sem_visita',1 if not x.get('visits30') else 0),('com_venda30',1 if a.get('u30') else 0)):
        grp[g][k]+=v; grp['TOTAL'][k]+=v
for g,c in grp.items(): c['conv%']=round(c['unid30']/c['visitas30']*100,2) if c['visitas30'] else 0
print('\nA2 ENERGIA x RETORNO 30d'); [print(g,{k:round(v,2) for k,v in c.items()}) for g,c in grp.items()]
# vendas por anuncio fora da lista ativa
print('anuncios vendidos 60d nao ativos', len([i for i in A if i not in it]))
# catalogo disputa
cat=[x for x in it.values() if x['catalog']]
print('\nCATALOGO status',Counter(x.get('ptw_status') for x in cat))
# Sinaleiro por anuncio vendido (60d)
sin=[]
for i,a in A.items():
    x=it.get(i,{}); pct=round(a['mc60']/a['r60']*100,1) if a['r60'] and not a['mc_inc'] else None
    cor=None if pct is None else ('VERMELHO' if pct<10 else 'LARANJA' if pct<15 else 'AMARELO' if pct<20 else 'VERDE')
    sin.append({'id':i,'sku':cu.get(i,{}).get('sku') or x.get('sku'),'title':(x.get('title') or '?')[:45],'catalog':x.get('catalog'),'price':x.get('price'),'u60':a['u60'],'r60':round(a['r60'],2),'mc60':round(a['mc60'],2) if not a['mc_inc'] else None,'pct':pct,'cor':cor or 'INCOMPLETA (custo ausente)','cstat':cu.get(i,{}).get('status'),'visits30':x.get('visits30'),'ativo':i in it})
sin.sort(key=lambda r:-r['r60']); json.dump(sin,open(D+'sinaleiro60.json','w'),ensure_ascii=False,indent=0)
print('\nSINALEIRO cores',Counter(r['cor'] for r in sin))
# Pareto
def par(key,label):
    v=[(r['id'],r[key] or 0) for r in sin if (r[key] or 0)>0]; v.sort(key=lambda t:-t[1]); T=sum(t[1] for t in v); acc=0;n80=None
    for k,(i,x) in enumerate(v,1):
        acc+=x
        if n80 is None and acc>=0.8*T: n80=k
    print(f'PARETO {label}: total {T:.2f} | {n80} de {len(v)} anuncios ({n80/len(v)*100:.0f}%) fazem 80% | de {len(it)} ativos = {n80/len(it)*100:.1f}%')
print(); par('r60','faturamento'); par('mc60','contribuição (só custo conhecido)'); par('u60','unidades')
tot_r=sum(r['r60'] for r in sin); tot_mc=sum(r['mc60'] or 0 for r in sin); print('receita60',round(tot_r,2),'mc60 conhecida',round(tot_mc,2),'receita com custo ausente',round(sum(r['r60'] for r in sin if r['mc60'] is None),2))
# qualidade: pendencias que dependem do vendedor x estrutura
it_l=list(it.values()); print('\nQUALIDADE níveis',Counter(x.get('level') for x in it_l))
med=[x for x in it_l if x.get('level')=='medium']
print('medium pend',Counter(k for x in med for k in x['pend']).most_common())
print('medium sem venda60',sum(1 for x in med if x['id'] not in A),'medium sem visita30',sum(1 for x in med if not x.get('visits30')))
print('ativos sem visita 30d',sum(1 for x in it_l if not x.get('visits30')),'ativos sem venda 60d',sum(1 for x in it_l if x['id'] not in A))
print('fotos <6',sum(1 for x in it_l if x['npics']<6),'fotos dist',Counter(min(x['npics'],10) for x in it_l))
