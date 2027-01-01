import sys,json
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
it={o['id']:o for o in json.load(open(S+'/steck1312/itens.json'))}
# modelo Magalu -> (custo provisório por unidade = total da linha / 5, anúncios)
M={'SDD62C20 2P 20A':(19.90,['MLB8079285964']),
   'SDD62C25 2P 25A':(19.90,[]),
   'SDD62C32 2P 32A':(19.90,['MLB5634653623','MLB5628303993']),
   'SDD62C40 2P 40A':(19.90,['MLB8079286000','MLB5628313525']),
   'SDD62C63 2P 63A':(19.90,['MLB5634676291','MLB5628313563']),
   'SDD61C16 1P 16A':(5.90,['MLB8072209102','MLB8129320764']),
   'SDD61C25 1P 25A':(5.90,['MLB8072209136','MLB5652764131'])}
def alvo(C,o,pa):
    calc.ALVO=pa
    r=calc.preco_alvo(C,o['id'],o['lt'],o['cat'],o['fg'])
    calc.ALVO=0.10
    return r
res=[]
for mod,(Cm,ids) in M.items():
    if not ids: print(mod,'-> SEM ANÚNCIO NO ML'); continue
    for iid in ids:
        o=it[iid]; Cn=o['custo_nf']
        r=dict(modelo=mod,id=iid,status=o['status'],catalogo=o['catalogo'],preco=o['preco'],est=o['est'],vend=o['vendidos'],custo_nf=Cn,fonte=o['fonte'],custo_magalu=Cm)
        a=calc.conta(o['preco'],Cn,iid,o['lt'],o['cat'],o['fg']) if Cn else None
        b=calc.conta(o['preco'],Cm,iid,o['lt'],o['cat'],o['fg'])
        r['hoje_nf']=a; r['hoje_magalu']=b
        deal=[p for p in o['promos'] if p[0]=='P-MLB18407186' and p[2]!='candidate']
        if deal:
            dp=deal[0][3]; r['natal']=dp
            r['natal_nf']=calc.conta(dp,Cn,iid,o['lt'],o['cat'],o['fg']) if Cn else None
            r['natal_magalu']=calc.conta(dp,Cm,iid,o['lt'],o['cat'],o['fg'])
        r['p5_magalu']=alvo(Cm,o,0.05); r['p10_magalu']=alvo(Cm,o,0.10)
        if Cn: r['p5_nf']=alvo(Cn,o,0.05); r['p10_nf']=alvo(Cn,o,0.10)
        if o['catalogo']:
            r['ptw']=calc.G(f'/items/{iid}/price_to_win?siteId=MLB&version=v2')
        res.append(r)
json.dump(res,open(S+'/steck1312/simula.json','w'),ensure_ascii=False,indent=1,default=str)
f=lambda c:('%.2f/%.2f(%s%%)'%(c['preco'],c['lucro'],c['margem_merc'])) if c else '-'
for r in res:
    print(r['modelo'],r['id'],r['status'],'CAT' if r['catalogo'] else 'prop','preço',r['preco'],'| custo NF',r['custo_nf'],'| hoje NF',f(r['hoje_nf']),'| hoje Magalu',f(r['hoje_magalu']),
      '| natal',r.get('natal'),f(r.get('natal_nf')),f(r.get('natal_magalu')) if r.get('natal') else '',
      '| 5%Mg',f(r['p5_magalu']),'10%Mg',f(r['p10_magalu']),'| 5%NF',f(r.get('p5_nf')),'10%NF',f(r.get('p10_nf')))
    if r.get('ptw'): 
        p=r['ptw']; print('   ptw:',{k:p.get(k) for k in ('status','price_to_win','current_price','competitors_sharing_first_place','visit_share','consistent','reason')} if isinstance(p,dict) else p)
