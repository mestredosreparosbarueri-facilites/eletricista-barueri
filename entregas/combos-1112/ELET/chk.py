import json
T=json.load(open('titulos.json'))
base=['kit interruptor','kit tomada','radial ouro','caixa 4x2','caixinha de luz','tramontina','material elétrico','reforma elétrica']
K={'S':base+['interruptor simples','tomada 10a'],'T':base+['interruptor simples','tomada 20a'],'D':base+['interruptor duplo','tomada dupla']}
out=[];tot=0;ok=0
for k,t in T.items():
    d=open(f'desc_{k}.txt').read().lower(); falta=[w for w in K[k[0]] if w not in d+' '+t.lower()]
    tot+=len(K[k[0]]); ok+=len(K[k[0]])-len(falta); out.append(f'| {k} | {len(K[k[0]])-len(falta)}/{len(K[k[0]])} | {", ".join(falta) or "-"} |')
print('\n'.join(out)); print(ok,'/',tot)
