# Steck com a base nova da margem (Paulo 13/12/2026): lucro / (mercadoria + imposto + embalagem/etiqueta). Só leitura.
import sys,json
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
it={o['id']:o for o in json.load(open(S+'/steck1312/itens.json'))}
M={'2P 20A':(19.90,['MLB8079285964']),'2P 32A':(19.90,['MLB5634653623']),'2P 40A':(19.90,['MLB8079286000']),
   '2P 63A':(19.90,['MLB5634676291']),'1P 16A':(5.90,['MLB8072209102','MLB8129320764']),'1P 25A':(5.90,['MLB8072209136','MLB5652764131'])}
def alvo(C,o,m):
    calc.ALVO=m; r=calc.preco_alvo(C,o['id'],o['lt'],o['cat'],o['fg']); calc.ALVO=0.10; return r
res=[]
for mod,(Cm,ids) in M.items():
    for iid in ids:
        o=it[iid]; Cn=o['custo_nf']; r=dict(modelo=mod,id=iid,catalogo=o['catalogo'],preco=o['preco'],custo_nf=Cn,custo_magalu=Cm)
        r['hoje_nf']=calc.conta(o['preco'],Cn,iid,o['lt'],o['cat'],o['fg']) if Cn else None
        r['hoje_mg']=calc.conta(o['preco'],Cm,iid,o['lt'],o['cat'],o['fg'])
        d=[p for p in o['promos'] if p[0]=='P-MLB18407186' and p[2]!='candidate']
        if d:
            r['natal']=d[0][3]
            r['natal_nf']=calc.conta(d[0][3],Cn,iid,o['lt'],o['cat'],o['fg']); r['natal_mg']=calc.conta(d[0][3],Cm,iid,o['lt'],o['cat'],o['fg'])
        for m in (0.05,0.10):
            r[f'p{int(m*100)}_mg']=alvo(Cm,o,m)
            if Cn: r[f'p{int(m*100)}_nf']=alvo(Cn,o,m)
        res.append(r)
json.dump(res,open(S+'/steck1312/simula2.json','w'),ensure_ascii=False,indent=1,default=str)
f=lambda c:'%.2f lucro %.2f base %.2f = %.1f%%'%(c['preco'],c['lucro'],c['base_margem'],c['margem']) if c else '-'
for r in res:
    print('==',r['modelo'],r['id'],'CAT' if r['catalogo'] else 'prop')
    for k in ('hoje_nf','hoje_mg','natal_nf','natal_mg','p5_mg','p10_mg','p5_nf','p10_nf'):
        if r.get(k): print('   %-9s'%k, f(r[k]))
