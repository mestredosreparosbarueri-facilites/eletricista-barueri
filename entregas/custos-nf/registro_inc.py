# Versão incremental (30/12/2026): parte do notas_entrada.json já gravado e soma os XMLs novos.
# O FluxoPro não é mais usado; o fator de embalagem já conferido é mantido.
# Registro de TODAS as notas de entrada (XML) da MDR e custo oficial por produto.
import re,glob,json,collections
import os
S='/tmp/claude-0/s/387704906097/scratchpad';AQ=os.path.dirname(os.path.abspath(__file__))
OLD=json.load(open(AQ+'/custo_oficial.json'))
CNPJ='64521657000187'
B0=json.load(open(AQ+'/notas_entrada.json'));notas=B0['notas'];linhas=B0['linhas'];ANTES=set(notas)
for f in sorted(glob.glob(S+'/**/*.xml',recursive=True)):
    if '/custos_nf/' in f: continue
    try:x=open(f,encoding='utf-8',errors='ignore').read()
    except:continue
    if '<infNFe' not in x:continue
    ch=(re.search(r'Id="NFe(\d{44})"',x) or [0,None])[1]
    if not ch or ch in notas:continue
    dest=(re.search(r'<dest>.*?<CNPJ>(\d+)</CNPJ>',x,re.S) or [0,''])[1]
    if dest!=CNPJ:continue
    if '<cStat>101</cStat>' in x: continue  # cancelada
    nnf=re.search(r'<nNF>(\d+)</nNF>',x)[1];dt=re.search(r'<dhEmi>(.{10})',x)[1]
    em=re.search(r'<emit>.*?<xNome>(.*?)</xNome>',x,re.S)[1]
    forn='MARTINS' if 'MARTINS' in em.upper() else ('BARUERI ATACADISTA' if 'BARUERI' in em.upper() else em[:30])
    vnf=float(re.search(r'<vNF>(.*?)</vNF>',x)[1])
    notas[ch]={'nf':nnf,'data':dt,'forn':forn,'vNF':vnf,'arquivo':f.replace(S+'/','')}
    for d in re.findall(r'<det nItem.*?</det>',x,re.S):
        g=lambda t:(re.search(f'<{t}>(.*?)</{t}>',d) or [None,None])[1]
        q=float(g('qCom'));vp=float(g('vProd'))
        tot=vp-float(g('vDesc') or 0)+float(g('vIPI') or 0)+float(g('vICMSST') or 0)+float(g('vFrete') or 0)+float(g('vOutro') or 0)+float(g('vSeg') or 0)
        ean=g('cEAN') or '';ean=ean if ean.isdigit() else ''
        linhas.append({'chave':ch,'nf':nnf,'data':dt,'forn':forn,'ean':ean,'cprod':g('cProd'),'desc':g('xProd'),'un':g('uCom'),'q':q,'vUnCom':float(g('vUnCom')),'total':round(tot,2),'custo_un_nf':round(tot/q,4)})
# chave do produto: EAN; sem EAN -> fornecedor+codigo
grp=collections.defaultdict(list)
for l in linhas: grp[l['ean'] or (l['forn']+':'+l['cprod'])].append(l)
fp={}
PACK=re.compile(r'(?:C/|CX\s*C?/?|PCT\s*C?/?|CENTO|C\.)\s*(\d{2,4})',re.I)
out={}
for k,ls in grp.items():
    ls.sort(key=lambda l:(l['data'],l['nf']))
    ult=ls[-1]
    # lote do estoque = maior compra (em quantidade) entre as compras; empate -> mais recente
    lote=max(ls,key=lambda l:(l['q'],l['data']))
    avulsas=[l for l in ls if l['q']<=2 and lote['q']>l['q']]
    alertas=[]
    regra='ultima_nf'
    base=ult
    if ult['q']<=2 and lote['q']>ult['q'] and lote is not ult:
        base=lote;regra='lote_maior (ultima foi compra avulsa de %g)'%ult['q']
        if abs(ult['custo_un_nf']-lote['custo_un_nf'])/lote['custo_un_nf']>0.15:
            alertas.append('avulsa %s em %s a %.2f x lote %s a %.2f'%(ult['nf'],ult['data'],ult['custo_un_nf'],lote['nf'],lote['custo_un_nf']))
    # Regra Paulo 12/12: Steck = NF Martins (lote), nunca compra avulsa da Barueri
    mart=[l for l in ls if l['forn']=='MARTINS']
    if mart and base['forn']!='MARTINS':
        base=mart[-1];regra='Steck: NF Martins (regra Paulo 12/12)';alertas.append('ignorada compra avulsa %s a %.2f'%(ult['nf'],ult['custo_un_nf']))
    precs=[l['custo_un_nf'] for l in ls]
    if max(precs)/min(precs)>1.3: alertas.append('CONFERIR: notas com custo de %.2f a %.2f'%(min(precs),max(precs)))
    fator=1;mp=PACK.search(base['desc'] or '')
    fpp=fp.get(base['ean'] or '-',[])
    # conversao de embalagem: NF por cento/caixa vs FP por unidade
    if fpp:
        c=fpp[0]['cost_price'] or 0
        for n in (1000,500,200,100,50,25,20,12,10):
            if c>0 and abs(base['custo_un_nf']/n-c)/c<0.12 and base['custo_un_nf']/c>1.5:
                fator=n;break
    if k in OLD and OLD[k]['fator_emb']>1 and OLD[k]['un_nf']==base['un']:fator=OLD[k]['fator_emb']
    if fator==1 and mp and base['un'] and base['un'].upper() in('CT','CX','PC','PCT','CEN','CENTO'):
        fator=int(mp.group(1));alertas.append('embalagem pela descricao: %s'%base['desc'])
    if fator>1: alertas.append('NF por embalagem de %d (un %s); custo dividido'%(fator,base['un']))
    custo=round(base['custo_un_nf']/fator,4)
    precos=sorted(set(round(l['custo_un_nf'],2) for l in ls))
    if len(precos)>1 and (max(precos)-min(precos))/min(precos)>0.25 and not avulsas:
        alertas.append('preco variou %.2f a %.2f entre notas'%(min(precos),max(precos)))
    out[k]={'ean':base['ean'],'desc':base['desc'],'forn':base['forn'],'custo_oficial':custo,'fonte_nf':base['nf'],'fonte_data':base['data'],'qtd_lote':base['q'],'un_nf':base['un'],'fator_emb':fator,'regra':regra,
      'fp_custo':[p['cost_price'] for p in fpp],'fp_nome':[p['name'] for p in fpp],'fp_id':[p['id'] for p in fpp],
      'historico':[{'nf':l['nf'],'data':l['data'],'forn':l['forn'],'q':l['q'],'un':l['un'],'custo_un_nf':l['custo_un_nf']} for l in ls],'alertas':alertas}
json.dump({'notas':notas,'linhas':linhas},open(AQ+'/notas_entrada.json','w'),ensure_ascii=False,indent=0)
json.dump(out,open(AQ+'/custo_oficial.json','w'),ensure_ascii=False,indent=0)
print('notas',len(notas),'linhas',len(linhas),'produtos',len(out),'sem_ean',sum(1 for v in out.values() if not v['ean']))
print('com fp',sum(1 for v in out.values() if v['fp_custo']),'avulsa->lote',sum(1 for v in out.values() if v['regra']!='ultima_nf'),'emb',sum(1 for v in out.values() if v['fator_emb']>1))

print('novas',sorted((notas[c]['data'],notas[c]['nf'],notas[c]['forn'],notas[c]['vNF']) for c in notas if c not in ANTES))
