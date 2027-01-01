# Lista "não recomprar" (pedido do Paulo 12/12): SKUs dos anúncios em liquidação, com vendas de TODOS os anúncios do mesmo SKU no ML (30 dias).
import json, re
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
R={l['id']:l for l in json.load(open(S+'refaz1212/escala_rel_1212.json'))}
CF={c['id']:c for c in json.load(open(S+'refaz1212/custo_final_1212.json'))}
CO=json.load(open(E+'custo_oficial.json'))
def forn(i):
    c=CF.get(i) or {}; g=c.get('gtin')
    if g and g in CO: return CO[g].get('forn')
    m=re.search(r'NF (\d+)',c.get('fonte') or '')
    if m:
        for v in CO.values():
            if v.get('fonte_nf')==m.group(1) or any(h.get('nf')==m.group(1) for h in v.get('historico',[])): return v.get('forn')
    return None
liq={}
for r in json.load(open(E+'log_natal_liquidacao_1212.json')): liq[r['id']]=('Natal empate',r['deal_price'],r['lucro_unit'])
for r in json.load(open(E+'log_pos_cupom_1212.json')):
    if r['acao']=='Natal empate': liq[r['id']]=('Natal empate',r['deal_price'],r['lucro_unit'])
for r in json.load(open(E+'log_natal_lote2_1212.json')):
    if r['sku']!='MDR035': liq[r['id']]=('Natal empate' if r['lucro_unit']>=0 else 'Natal perda pequena',r['deal_price'],r['lucro_unit'])
for r in json.load(open(E+'log_queima_piso_1212.json')):
    if r['acao']=='Natal queima': liq[r['id']]=('Natal queima',r['deal_price'],r['lucro_unit'])
    elif r['acao']=='preço empate': liq[r['id']]=('Preço normal no empate (sem convite)',r['novo'],r['lucro_novo'])
    elif r['acao']=='Natal piso 12,51': liq[r['id']]=('Natal empate',r['deal_price'],r['lucro_unit'])
assert all(r.get('ok') for f in ('log_natal_liquidacao_1212.json','log_pos_cupom_1212.json','log_natal_lote2_1212.json','log_queima_piso_1212.json') for r in json.load(open(E+f)) if 'pulado' not in r), 'há registro não conferido'
porsku=defaultdict(list)
for i,l in R.items(): porsku[l['sku']].append(l)
linhas=[]
for sku in sorted({R[i]['sku'] for i in liq}):
    todos=porsku[sku]; v=sum(x['vendas30'] or 0 for x in todos); vis=sum(x['visitas30'] or 0 for x in todos)
    meus=[i for i in liq if R[i]['sku']==sku]; outros=[x for x in todos if x['id'] not in liq]
    l0=R[meus[0]]; c0=CF.get(meus[0]) or {}
    linhas.append(dict(sku=sku,produto=l0['titulo'],decisao='NÃO RECOMPRAR' if v==0 else 'REAVALIAR (vendeu por outro anúncio)',
        vendas30_sku=v,visitas30_sku=vis,custo=l0['custo'],fonte=c0.get('fonte'),fornecedor=forn(meus[0]),
        anuncios_liq=', '.join(f"{i} {liq[i][0]} a {liq[i][1]:.2f} (lucro/un {liq[i][2]:+.2f})" for i in meus),
        outros_anuncios=', '.join(f"{x['id']} ({x['grupo'][:22]}, {x['vendas30']} vendas)" for x in outros) or '-',
        vencedor=f"{l0.get('preco_vencedor')} | vantagens dele: {l0.get('vantagens_vencedor') or '-'}",estoque_ml=l0.get('estoque')))
json.dump(linhas,open(S+'refaz1212/nao_recomprar_1212.json','w'),ensure_ascii=False,indent=1)
wb=Workbook(); ws=wb.active; ws.title='Não recomprar'
cab=['Decisão','SKU','Produto','Vendas 30d (todos os anúncios do SKU no ML)','Visitas 30d','Custo NF (R$/un)','Nota fiscal (fonte do custo)','Fornecedor',
     'Anúncio(s) em liquidação: o que foi feito','Outros anúncios do mesmo SKU','Vencedor do catálogo: preço | vantagens','Estoque no ML (não conferido)']
ws.append(cab)
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78'); c.alignment=Alignment(wrap_text=True,vertical='top')
for x in sorted(linhas,key=lambda x:(x['decisao']!='NÃO RECOMPRAR',x['sku'])):
    ws.append([x['decisao'],x['sku'],x['produto'],x['vendas30_sku'],x['visitas30_sku'],x['custo'],x['fonte'],x['fornecedor'] or 'não achei na nota',
               x['anuncios_liq'],x['outros_anuncios'],x['vencedor'],x['estoque_ml']])
    cor='F8CBAD' if x['decisao']=='NÃO RECOMPRAR' else 'FFE699'
    ws.cell(ws.max_row,1).fill=PatternFill('solid',fgColor=cor)
for col,w in zip('ABCDEFGHIJKL',(22,14,48,14,10,10,48,24,60,45,40,12)): ws.column_dimensions[col].width=w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='C2'
n=wb.create_sheet('Como foi feito')
for t in ['Lista pedida pelo Paulo em 12/12/2026: "me dê uma lista para não voltar a comprar".',
          'Base: os 49 anúncios de catálogo que não ganham a vitrine nem com lucro zero e não venderam em 30 dias (12/11 a 12/12), agora em liquidação.',
          'Vendas e visitas: API do Mercado Livre (pedidos e /visits/time_window), somando TODOS os anúncios do mesmo SKU no ML.',
          'NÃO RECOMPRAR = nenhum anúncio do SKU vendeu no ML em 30 dias. REAVALIAR = outro anúncio do mesmo SKU vendeu.',
          'Custo: nota fiscal de compra (custo_final_1212.json / custo_oficial.json). Fornecedor: da mesma nota (quando achei).',
          'NÃO CONFERIDO: vendas na Shopee, na Amazon e uso nas obras (FluxoPro). Um item pode não vender no ML e ser usado na obra.',
          'NÃO CONFERIDO: estoque físico. O número do ML (ex.: 1000, 300) não foi comparado com Bling/FluxoPro.',
          'Lucro/un: preço - tarifa ML (API) - frete do vendedor (API) - 4% Simples - 0,65 - custo da nota.']:
    n.append([t])
n.column_dimensions['A'].width=130
wb.save(E+'nao_recomprar_1212.xlsx')
from collections import Counter
print(len(linhas),'SKUs',Counter(x['decisao'] for x in linhas))
for x in sorted(linhas,key=lambda x:(x['decisao']!='NÃO RECOMPRAR',x['sku'])): print(x['decisao'][:13],x['sku'],'|',x['produto'][:55],'| vend',x['vendas30_sku'],'| forn',x['fornecedor'],'|',x['outros_anuncios'][:90])
