# Monta a planilha da conta de cada anúncio (só leitura, nada é gravado no ML).
import json, os, csv
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E = '/home/user/eletricista-barueri/entregas/custos-nf/'
R = json.load(open(S + 'refaz1212/calc_1212.json'))
CF = {o['id']: o for o in json.load(open(S + 'refaz1212/custo_final_1212.json'))}
PISO = 12.99

# mudanças de preço que fiz em 11 e 12/12 (arquivos gravados na hora)
MUD = {}
for f in ['play_kits_5pct_1212', 'precos_7pct_1212', 'catalogo_precos_1212', 'catalogo_precos_1212_custos_corrigidos',
          'catalogo_ajuste_5pct_ganhadores_1212', 'conserto_precos_1212']:
    for x in json.load(open(E + f + '.json')):
        m = MUD.setdefault(x['id'], dict(antes=None, arquivos=[]))
        if m['antes'] is None and x.get('antes') is not None: m['antes'] = x['antes']
        m['arquivos'].append(f'{f}: {x.get("antes") if x.get("antes") is not None else "antes não gravado"} -> {x.get("depois")}')
CUPOM = set(json.load(open(S + 'cupom_volta_38.json')))

def sinal(m):
    if m is None: return 'SEM NOTA'
    if m < 10: return 'VERMELHO'
    if m < 15: return 'LARANJA'
    if m < 20: return 'AMARELO'
    return 'VERDE'

def br(v):
    return '' if v is None else (f'{v:.2f}'.replace('.', ',') if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v))

linhas = []
for r in R:
    if 'erro' in r:
        linhas.append(dict(id=r['id'], erro=r['erro'])); continue
    a = r['atual']; p = r.get('p10') or {}; q = r.get('p10_outro_frete') or {}; d = r.get('disputa') or {}
    cn = d.get('conta_no_preco_ganhar') or {}
    m = MUD.get(r['id'])
    pf = p.get('preco')
    sug = max(pf, PISO) if pf else None
    linhas.append(dict(
        id=r['id'], sku=r['sku'], titulo=r['titulo'], status=r['status'], tipo=('Premium' if r['tipo'] == 'gold_pro' else 'Clássico' if r['tipo'] == 'gold_special' else r['tipo']),
        catalogo='sim' if r['catalogo'] else 'não', frete_gratis='sim' if r['frete_gratis'] else 'não', estoque=r['estoque'], vendidos=r['vendidos'],
        custo_status=r['custo_st'], custo=r['custo'], custo_fonte=r['custo_fonte'], alerta=r['custo_alerta'],
        preco_lista=r['preco_lista'], preco_venda=r['preco_venda'], promo=r['promo'] or '',
        tarifa=a['tarifa'], pct=a['pct_tarifa'], tarifa_fixa=a['tarifa_fixa'], frete=a['frete'], imposto=a['imposto'], etiqueta=a['etiqueta'],
        lucro=a['lucro'], margem=a['margem_merc'], sinal=sinal(a['margem_merc']),
        p10=pf, p10_faixa=p.get('faixa'), p10_lucro=p.get('lucro'), p10_margem=p.get('margem_merc'), p10_frete=p.get('frete'), p10_tarifa=p.get('tarifa'),
        abaixo_piso='sim' if p.get('abaixo_piso') else '', sugerido=sug,
        outro_frete_gratis=('sim' if q.get('frete_gratis') else 'não') if q else '', outro_p10=q.get('preco'), outro_frete=q.get('frete'),
        disputa=d.get('status') or (d.get('erro', '')[:60] if d else ''), preco_ganhar=d.get('preco_ganhar'), margem_no_ganhar=cn.get('margem_merc'),
        vencedor=d.get('vencedor'), preco_vencedor=d.get('preco_vencedor'),
        mexi_1112=('sim' if m else ''), preco_antes_1112=m['antes'] if m else None, historico=' | '.join(m['arquivos']) if m else '',
        cupom_0020=('sim' if r['id'] in CUPOM else '')))

json.dump(linhas, open(S + 'refaz1212/relatorio_1212.json', 'w'), ensure_ascii=False, indent=1)

COLS = [('id', 'Anúncio'), ('sku', 'SKU'), ('titulo', 'Título'), ('status', 'Status'), ('tipo', 'Tipo'), ('catalogo', 'Catálogo'),
        ('frete_gratis', 'Frete grátis'), ('estoque', 'Estoque'), ('vendidos', 'Vendidos'),
        ('custo_status', 'Custo'), ('custo', 'Mercadoria (NF)'), ('custo_fonte', 'Fonte do custo'), ('alerta', 'Alerta do custo'),
        ('preco_lista', 'Preço anúncio'), ('preco_venda', 'Preço venda (com promoção)'), ('promo', 'Promoção ativa'),
        ('tarifa', 'Tarifa ML R$'), ('pct', 'Tarifa %'), ('tarifa_fixa', 'Tarifa fixa'), ('frete', 'Frete vendedor'), ('imposto', 'Imposto 4%'),
        ('etiqueta', 'Etiqueta+emb.'), ('lucro', 'Lucro R$ hoje'), ('margem', 'Margem % s/ mercadoria hoje'), ('sinal', 'Sinaleiro hoje'),
        ('p10', 'Preço p/ 10% (fórmula)'), ('p10_faixa', 'Faixa'), ('p10_tarifa', 'Tarifa no preço 10%'), ('p10_frete', 'Frete no preço 10%'),
        ('p10_lucro', 'Lucro no preço 10%'), ('p10_margem', 'Margem no preço 10%'), ('abaixo_piso', 'Abaixo do piso 12,99'), ('sugerido', 'Preço 10% com piso'),
        ('outro_frete_gratis', 'Outro modo: frete grátis'), ('outro_p10', 'Preço 10% no outro modo'), ('outro_frete', 'Frete no outro modo'),
        ('disputa', 'Catálogo: situação'), ('preco_ganhar', 'Preço p/ ganhar'), ('margem_no_ganhar', 'Margem no preço p/ ganhar'),
        ('vencedor', 'Vencedor'), ('preco_vencedor', 'Preço do vencedor'),
        ('mexi_1112', 'Mexi em 11-12/12'), ('preco_antes_1112', 'Preço antes de 11-12/12'), ('historico', 'O que mudei'), ('cupom_0020', 'Na tarefa do cupom 00:20')]
NUM = {'custo', 'preco_lista', 'preco_venda', 'tarifa', 'pct', 'tarifa_fixa', 'frete', 'imposto', 'etiqueta', 'lucro', 'margem', 'p10', 'p10_tarifa',
       'p10_frete', 'p10_lucro', 'p10_margem', 'sugerido', 'outro_p10', 'outro_frete', 'preco_ganhar', 'margem_no_ganhar', 'preco_vencedor', 'preco_antes_1112',
       'estoque', 'vendidos'}

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
wb = Workbook(); ws = wb.active; ws.title = 'Conta por anúncio'
ws.append([c[1] for c in COLS])
for c in ws[1]: c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
COR = {'VERMELHO': 'F8CBAD', 'LARANJA': 'FCE4D6', 'AMARELO': 'FFF2CC', 'VERDE': 'E2EFDA', 'SEM NOTA': 'D9D9D9'}
ordem = {'active': 0, 'paused': 1}
for l in sorted(linhas, key=lambda x: (ordem.get(x.get('status'), 2), x.get('sinal', ''), x.get('id'))):
    if 'erro' in l:
        ws.append([l['id']] + [''] * (len(COLS) - 2) + [l['erro']]); continue
    ws.append([l.get(k) for k, _ in COLS])
    cor = COR.get(l['sinal'])
    if cor:
        ws.cell(row=ws.max_row, column=[k for k, _ in COLS].index('sinal') + 1).fill = PatternFill('solid', fgColor=cor)
for i, (k, _) in enumerate(COLS, 1):
    ws.column_dimensions[get_column_letter(i)].width = 48 if k in ('titulo', 'custo_fonte', 'historico', 'alerta') else 14
    if k in NUM:
        for row in ws.iter_rows(min_row=2, min_col=i, max_col=i):
            for c in row: c.number_format = '0' if k in ('estoque', 'vendidos') else '#,##0.00'
ws.freeze_panes = 'D2'; ws.auto_filter.ref = ws.dimensions

ws2 = wb.create_sheet('Como foi calculado')
for t in ['Conta feita em 12/12/2026 pela API do Mercado Livre, só leitura. Nada foi alterado no ML, Bling, FluxoPro ou Shopee.',
          'Mercadoria = custo da nota fiscal de compra (XML) por unidade, ou compra no próprio ML (cola Tekbond). Kit = soma das peças x quantidade.',
          'Tarifa ML = API /sites/MLB/listing_prices no preço, tipo e categoria do anúncio (comissão % + tarifa fixa).',
          'Frete do vendedor = API /users/{id}/shipping_options/free no preço do anúncio, com o frete grátis como está no anúncio (a partir de R$ 79 é obrigatório).',
          'Imposto = 4% do preço. Etiqueta + embalagem = R$ 0,65.',
          'Lucro = preço - tarifa ML - frete - imposto - 0,65 - mercadoria. Margem = lucro / mercadoria (sobre a mercadoria, não sobre taxa e frete).',
          'Preço p/ 10% = menor preço em que o lucro é pelo menos 10% da mercadoria: (frete + mercadoria + 0,65 + 10% da mercadoria + tarifa fixa) / (1 - % tarifa - 4%), conferido de novo na API no preço achado.',
          'Faixas de tarifa e frete medidas na API hoje: tarifa fixa só até R$ 12,50 (de R$ 12,51 para cima é zero); comissão cai a partir de R$ 150; frete muda em R$ 19, 49, 79, 100, 120, 150 e 200 (o valor depende do peso).',
          'Piso de R$ 12,99: regra de 28/11 (agente-comercial). A coluna "Preço 10% com piso" usa o maior entre a fórmula e 12,99.',
          'Sinaleiro (margem sobre a mercadoria): vermelho < 10%, laranja 10-15%, amarelo 15-20%, verde 20% ou mais.',
          'SEM NOTA = não achei nota de compra nas 30 notas (XML) nem nas compras do ML; o motivo está na coluna "Fonte do custo".']:
    ws2.append([t])
ws2.column_dimensions['A'].width = 160
out = E + 'conta_anuncios_ml_1212.xlsx'
wb.save(out)
print('ok', out, len(linhas))
