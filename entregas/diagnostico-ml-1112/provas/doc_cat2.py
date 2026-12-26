import json,collections
c=json.load(open('cat2.json'));g=json.load(open('cat2_grupos.json'));ln=json.load(open('linhas60.json'))
u60=collections.Counter()
for l in ln: u60[l['id']]+=l['qty']
f=lambda v:('%.2f'%v).replace('.',',') if isinstance(v,(int,float)) else str(v)
def row(o,cols): return '| '+' | '.join(cols(o))+' |'
L=['# Catálogo e prejuízo — Mercado Livre — 11/12/2026','',
'Fonte: API do ML (preço, promoção, preço para ganhar, vencedor, tarifa, frete list_cost) consultada hoje; custo = **última NF de compra por EAN** (XMLs no scratchpad; mais recente 10/12/2026). Regra pedida pelo Paulo em 11/12: no catálogo, concorrer até **8%** de margem (a cor do Sinaleiro continua aparecendo). Fórmula: P − custo − 4%P − tarifa − frete − 0,65.','',
'Colunas: **0x0** = preço de zero a zero; **8%** = preço para 8% de margem; **Venc.** = preço do anúncio que está ganhando.','']
def sec(t,ids,extra=None):
    L.append(f'## {t} ({len(ids)})');L.append('');L.append('| Anúncio | Produto | Hoje | Margem hoje | Para ganhar | Margem no ganhar | Venc. | 0x0 | 8% | Custo | Visitas 30d | Vendas 60d |');L.append('|'+'---|'*12)
    for i in sorted(ids,key=lambda i:(-u60[i],-c[i]['visits30'])):
        o=c[i];L.append(row(o,lambda o:[i,o['title'][:45],f(o['efetivo'])+(' promo' if o['promo'] else ''),f(o.get('pct_atual'))+'%',f(o.get('ptw')),f(o.get('pct_ptw'))+'%',f(o.get('winner_price')),f(o['p0']),f(o['p8']),f(o['custo'])+' '+o['cstat'][:4],str(o['visits30']),str(u60[i])]))
    L.append('')
sec('A — Ganha já com 8% ou mais no preço para ganhar',g['ganhaveis'])
sec('B — Perto: preço para ganhar entre 0% e 8%',g['perto'])
sec('C — Preço para ganhar abaixo do zero a zero (o vencedor tem frete grátis/Full)',g['abaixo'])
sec('D — Já ganhando',g['ganhando'])
L.append('## E — Todos os anúncios com prejuízo hoje (margem < 0)');L.append('');L.append('| Anúncio | Produto | Tipo | Hoje | Custo | Frete | Margem | 0x0 | 8% | Vendas 60d |');L.append('|'+'---|'*10)
for i in sorted(g['prejuizo'],key=lambda i:c[i]['pct_atual']):
    o=c[i];L.append(f"| {i} | {o['title'][:45]} | {'CAT' if o['catalog'] else 'PRÓPRIO'} | {f(o['efetivo'])}{' promo' if o['promo'] else ''} | {f(o['custo'])} {o['cstat'][:4]} | {f(o['frete'])} | {f(o['pct_atual'])}% | {f(o['p0'])} | {f(o['p8'])} | {u60[i]} |")
L+=['','## Custos que mudaram pela última NF (divergências)','']
for o in c.values():
    if o.get('custo_antigo') and o['custo'] and abs(o['custo']-o['custo_antigo'])>0.05: L.append(f"- {o['id']} {o['title'][:45]}: {f(o['custo_antigo'])} → **{f(o['custo'])}** ({o['fonte'][:90]})")
L+=['','Provas: provas/cat2.json, provas/nf_ultima.json, provas/cat2_grupos.json, scripts cat2*.py.']
open('/home/user/eletricista-barueri/entregas/diagnostico-ml-1112/CATALOGO_E_PREJUIZO.md','w').write('\n'.join(L))
