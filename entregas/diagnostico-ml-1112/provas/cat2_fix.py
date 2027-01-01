import json,re
b=json.load(open('cat2_base.json'));nf=json.load(open('nf_ultima.json'));cu=json.load(open('custos.json'))
div=[]
for i,o in b.items():
    e=o['gtin'];t=(o['title'] or '').lower()
    if not(e and e in nf): continue
    if '+' in t or ' e duplo' in t:  # kit misto: GTIN de 1 componente nao serve
        o.update({'custo':cu[i]['custo'],'cstat':cu[i]['status'],'fonte':'kit misto: '+cu[i]['fonte']});continue
    m=re.search(r'\bkit\s*(?:c/|com)?\s*(\d+)',t) or re.search(r'(\d+)\s*(?:unidades|unid|un\b|pe[cç]as|p[cç]s)',t)
    n=int(m.group(1)) if m else 1
    u=nf[e]['custo_un'];o['custo']=round(u*n,2);o['n']=n
    o['fonte']=f"NF {nf[e]['nf']} de {nf[e]['data']} ({nf[e]['desc']}) {u} x {n}"
    if o['custo_antigo'] and not 0.6<o['custo']/o['custo_antigo']<1.6: div.append((i,o['title'][:45],o['custo_antigo'],o['custo'],o['fonte'][:70]))
json.dump(b,open('cat2_base.json','w'),ensure_ascii=False)
for d in div: print(d)
