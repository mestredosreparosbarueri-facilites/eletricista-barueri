import json,re,unicodedata
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
d=json.load(open(S+'/custos_nf/custo_oficial.json'));fp=json.load(open(S+'/diag1112/fp_stock.json'))
def tk(s):
    s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().upper()
    return set(w for w in re.findall(r'[A-Z]{3,}|\d+(?:[.,/]\d+)?',s) if w not in('COM','PARA','UNIVERSAL','BRANCO','BCA'))
usados={i for v in d.values() for i in v['fp_id']}
res=[]
for p in fp:
    if p['id'] in usados or p.get('ean') or not (p.get('quantity') or 0)>0: continue
    if 'kit' in (p['name'] or '').lower() or p.get('unit')=='kit': continue
    a=tk(p['name']);an={w for w in a if w[0].isdigit()}
    best=None
    for k,v in d.items():
        b=tk(v['desc']);bn={w for w in b if w[0].isdigit()}
        if an!=bn and (an or bn) and not (an and an<=bn): continue
        sc=len(a&b)/max(1,len(a|b))
        if not best or sc>best[0]: best=(sc,k)
    if best and best[0]>=0.25:
        v=d[best[1]];res.append({'fp_id':p['id'],'fp_nome':p['name'],'fp_custo':p['cost_price'],'qtd':p['quantity'],'nf_desc':v['desc'],'ean_nf':best[1],'custo_nf':v['custo_oficial'],'nf':v['fonte_nf'],'score':round(best[0],2)})
    else: res.append({'fp_id':p['id'],'fp_nome':p['name'],'fp_custo':p['cost_price'],'qtd':p['quantity'],'nf_desc':None})
json.dump(res,open(S+'/custos_nf/fp_sem_ean_casamento.json','w'),ensure_ascii=False,indent=0)
ok=[r for r in res if r['nf_desc']];print('FP sem EAN (nao kit, com estoque):',len(res),'casados por nome:',len(ok),'sem nota:',len(res)-len(ok))
for r in sorted(ok,key=lambda r:-r['score']):
    dv=abs((r['fp_custo'] or 0)-r['custo_nf'])/r['custo_nf']
    print('%.2f'%r['score'],'DIV' if dv>0.05 else 'ok ',r['fp_nome'][:38],'|',r['nf_desc'][:34],r['fp_custo'],r['custo_nf'],r['nf'])
