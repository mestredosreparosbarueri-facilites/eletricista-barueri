import re,glob,json,os
best={}
fs=set(glob.glob('**/*.xml',recursive=True))
for f in fs:
    if '/viral/' in f or 'node_modules' in f: continue
    try: x=open(f,encoding='utf-8',errors='ignore').read()
    except: continue
    if '<infNFe' not in x: continue
    m=re.search(r'<dhEmi>(.*?)</dhEmi>',x) or re.search(r'<dEmi>(.*?)</dEmi>',x)
    if not m: continue
    dt=m.group(1)[:10]; nnf=(re.search(r'<nNF>(\d+)</nNF>',x) or [0,'?'])[1]
    emit=(re.search(r'<emit>.*?<xNome>(.*?)</xNome>',x,re.S) or [0,'?'])[1]
    dest=(re.search(r'<dest>.*?<CNPJ>(\d+)</CNPJ>',x,re.S) or [0,''])[1]
    if dest and dest!='64521657000187': continue  # so notas de compra para a MDR
    for d in re.findall(r'<det nItem.*?</det>',x,re.S):
        g=lambda t:(re.search(f'<{t}>(.*?)</{t}>',d) or [None,None])[1]
        ean=g('cEAN')
        if not ean or not ean.isdigit(): continue
        q=float(g('qCom'));vp=float(g('vProd'));ds=float(g('vDesc') or 0);ipi=float(g('vIPI') or 0);st=float(g('vICMSST') or 0);fr=float(g('vFrete') or 0);ou=float(g('vOutro') or 0)
        u=(vp-ds+ipi+st+fr+ou)/q
        rec={'ean':ean,'data':dt,'nf':nnf,'forn':emit[:40],'desc':g('xProd'),'un':g('uCom'),'q':q,'vUnCom':float(g('vUnCom')),'custo_un':round(u,4),'arquivo':f}
        if ean not in best or best[ean]['data']<dt: best[ean]=rec
json.dump(best,open('diag1112/nf_ultima.json','w'),ensure_ascii=False,indent=0)
print('EANs',len(best),'datas',sorted(set(v['data'] for v in best.values()))[-6:])
print(best.get('7892379008267'))
