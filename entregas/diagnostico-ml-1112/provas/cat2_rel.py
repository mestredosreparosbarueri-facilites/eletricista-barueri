import json,collections,datetime as dt
c=json.load(open('cat2.json'));ln=json.load(open('linhas60.json'))
u60=collections.Counter()
for l in ln: u60[l['id']]+=l['qty']
cat=[o for o in c.values() if o.get('catalog')]
print('CATALOGO',len(cat),collections.Counter(o.get('ptw_status') for o in cat))
G=[];P=[];S=[];W=[];NC=[]
for o in cat:
    o['u60']=u60[o['id']]
    if o.get('custo') is None: NC.append(o);continue
    st=o.get('ptw_status')
    if st in('winning','sharing_first_place'): W.append(o)
    elif st=='competing' and o.get('pct_ptw') is not None:
        if o['pct_ptw']>=8: G.append(o)
        elif o['ptw']>=o['p0']: P.append(o)
        else: S.append(o)
    else: NC.append(o)
def l(o,ex=''): return f"{o['id']} | {o['title'][:42]} | atual {o['efetivo']} ({o.get('pct_atual')}%) | ptw {o.get('ptw')} ({o.get('pct_ptw')}%) | p8 {o.get('p8')} | custo {o['custo']} {o['cstat'][:4]} | vis {o['visits30']} | u60 {o['u60']} | venc.boosts {o.get('winner_boosts')}{ex}"
print('\nA) GANHAVEIS >=8% no ptw:',len(G));[print(l(o)) for o in sorted(G,key=lambda o:-o['visits30'])]
print('\nB) PERTO: ptw entre 0% e 8%:',len(P));[print(l(o)) for o in sorted(P,key=lambda o:-o['visits30'])]
print('\nC) ptw abaixo do zero a zero:',len(S));[print(l(o)) for o in sorted(S,key=lambda o:-o['visits30'])]
print('\nD) JA GANHANDO:',len(W));[print(l(o)) for o in sorted(W,key=lambda o:-o['u60'])]
print('\nsem custo/sem ptw',len(NC),[ (o['id'],o['title'][:30],o.get('ptw_status')) for o in NC])
neg=[o for o in c.values() if o.get('pct_atual') is not None and o['pct_atual']<0]
print('\nPREJUIZO (<0%) no preco efetivo:',len(neg))
for o in sorted(neg,key=lambda o:o['pct_atual']): print(f"{o['id']} | {o['title'][:45]} | {'CAT' if o.get('catalog') else 'PROP'} | {o['efetivo']}{' promo' if o['promo'] else ''} | custo {o['custo']} {o['cstat'][:4]} | frete {o['frete']} | {o['pct_atual']}% | zero a zero {o['p0']} | 8% {o['p8']} | u60 {u60[o['id']]}")
json.dump({'ganhaveis':[o['id'] for o in G],'perto':[o['id'] for o in P],'abaixo':[o['id'] for o in S],'ganhando':[o['id'] for o in W],'prejuizo':[o['id'] for o in neg]},open('cat2_grupos.json','w'))
