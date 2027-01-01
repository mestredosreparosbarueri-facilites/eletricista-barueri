import json,re
b=json.load(open('cat2_base.json'));nf=json.load(open('nf_ultima.json'))
for i,o in b.items():
    if 'n' not in o or not o['custo_antigo']: continue
    e=o['gtin'];u=nf[e]['custo_un'];t=o['title'].lower()
    cands={1}|{int(x) for x in re.findall(r'\b(\d{1,3})\b',t) if 0<int(x)<=100}
    best=min(cands,key=lambda n:abs(u*n-o['custo_antigo']))
    r=u*best/o['custo_antigo']
    o['n']=best;o['custo']=round(u*best,2);o['fonte']=f"NF {nf[e]['nf']} de {nf[e]['data']} ({nf[e]['desc']}) {u} x {best}"
    o['divergente']= not 0.8<r<1.25
    if o['divergente']: print(i,o['title'][:50],'antigo',o['custo_antigo'],'NF',o['custo'],o['fonte'][:60])
json.dump(b,open('cat2_base.json','w'),ensure_ascii=False)
