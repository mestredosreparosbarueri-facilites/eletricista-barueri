# Classifica cada anúncio para escala com piso de 5% sobre a mercadoria (ordem do Paulo, 12/12). Só leitura.
import json, collections
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E = '/home/user/eletricista-barueri/entregas/custos-nf/'
R = {r['id']: r for r in json.load(open(S + 'refaz1212/calc_1212.json'))}
L = {l['id']: l for l in json.load(open(S + 'refaz1212/relatorio_1212.json'))}
X = json.load(open(S + 'refaz1212/escala_1212.json'))
VEND = X['vendas30']; ES = {o['id']: o for o in X['itens']}
FGB = json.load(open(S + 'refaz1212/fg_brecha_1212.json'))
MIN = 5.0

def bst(lst, st):
    return [b.get('id') for b in (lst or []) if b.get('status') == st]

linhas = []
for iid, r in R.items():
    l = L[iid]; e = ES.get(iid, {}); C = r.get('custo')
    a = r['atual']; m_hoje = a.get('margem_merc')
    vis = e.get('visitas30'); ven = VEND.get(iid, 0)
    w = e.get('ptw_raw') if isinstance(e.get('ptw_raw'), dict) else {}
    ptw = w.get('price_to_win'); st = w.get('status'); win = w.get('winner') or {}
    meus_op = bst(w.get('boosts'), 'opportunity'); meus_ok = bst(w.get('boosts'), 'boosted')
    venc_ok = bst(win.get('boosts'), 'boosted')
    el = e.get('eleg_raw') if isinstance(e.get('eleg_raw'), dict) else {}
    p5 = e.get('p5') or {}; p0 = e.get('p0') or {}; p5o = e.get('p5_outro_frete') or {}
    mg = e.get('melhor_ganhar') or {}
    g = acao = None; preco = None; marg = None; lucro = None; brecha = []
    if r['status'] != 'active':
        g = 'PAUSADO'; acao = 'fora da conta de escala agora (pausado)'
    elif not C:
        g = 'SEM NOTA'; acao = 'sem custo de nota: não dá para calcular'
    elif r['catalogo']:
        if not ptw:
            g = 'CATÁLOGO SEM PREÇO P/ GANHAR'; acao = f'API não deu preço para ganhar (status {st})'
        elif st in ('winning', 'sharing_first_place'):
            if m_hoje is not None and m_hoje >= MIN:
                g = 'CATÁLOGO JÁ GANHA'; acao = 'manter (depois subir aos poucos)'; preco = r['preco_venda']; marg = m_hoje; lucro = a['lucro']
            else:
                g = 'CATÁLOGO GANHA ABAIXO DE 5%'; acao = 'ganha hoje, mas abaixo de 5%: subir para o preço de 5% pode perder'; preco = p5.get('preco'); marg = p5.get('margem_merc'); lucro = p5.get('lucro')
        else:
            reason = w.get('reason') or []
            opc = []
            mm = mg.get('margem_merc')
            if mm is not None and 'no_improvement_price' not in reason and ptw >= C:
                opc.append(('preço', mg['preco'], mm, mg['lucro'], 'baixar para o preço de ganhar'))
            fb = FGB.get(iid)
            if fb:
                fc = fb['conta']
                opc.append(('frete grátis', fb['preco'], fc['margem_merc'], fc['lucro'],
                            f'ligar frete grátis e pôr {fb["preco"]:.2f}, 1 centavo abaixo do vencedor (estimado: a API confirma depois de ligar)'))
            boas = [o for o in opc if o[2] >= MIN]
            meio = [o for o in opc if 0 <= o[2] < MIN]
            if boas:
                o = max(boas, key=lambda x: x[2])
                g = 'CATÁLOGO GANHA JÁ (5% OU MAIS)' if o[0] == 'preço' else 'CATÁLOGO GANHA COM FRETE GRÁTIS (BRECHA)'
                acao = o[4]; preco = o[1]; marg = o[2]; lucro = o[3]
                if o[0] == 'preço' and mg['preco'] < ptw - 0.004: brecha.append(f'faixa de frete: {mg["preco"]:.2f} dá mais lucro que {ptw:.2f}')
            elif meio:
                o = max(meio, key=lambda x: x[2])
                g = 'CATÁLOGO SÓ ABAIXO DE 5%'; acao = o[4] + ' (fica entre 0% e 5%)'; preco = o[1]; marg = o[2]; lucro = o[3]
            else:
                g = 'CATÁLOGO SEM CHANCE (NEM COM 0%)'
                acao = ('preço não melhora a posição (o vencedor tem vantagens que eu não tenho)' if 'no_improvement_price' in reason or ptw < C
                        else 'preço para ganhar abaixo do custo total') + ('; com frete grátis dá prejuízo' if fb else '') + ': outro plano'
                preco = ptw; marg = mm; lucro = mg.get('lucro')
                if ptw < C: brecha.append(f'preço para ganhar {ptw:.2f} abaixo da própria mercadoria: suspeito, não seguir')
        if meus_op: brecha.append('vantagens que eu não tenho: ' + ', '.join(meus_op))
    else:
        if m_hoje is not None and m_hoje > MIN + 0.05:
            g = 'PRÓPRIO PODE BAIXAR PARA 5%'; acao = 'baixar para o preço de 5%'
        else:
            g = 'PRÓPRIO ABAIXO DE 5% (SOBE PARA 5%)'; acao = 'subir para o preço de 5%'
        preco = p5.get('preco'); marg = p5.get('margem_merc'); lucro = p5.get('lucro')
        es = el.get('status') if el else None
        if es and es not in ('NOT_ELIGIBLE',): brecha.append(f'catálogo: {es}')
    if C and p5o and p5 and p5o.get('preco') and p5.get('preco') and p5o['preco'] < p5['preco'] - 0.004:
        brecha.append(f'sem frete grátis o preço de 5% cai para {p5o["preco"]:.2f}')
    if r.get('modo_envio') != 'me2': brecha.append('sem Mercado Envios: frete 0 na conta (conferir)')
    linhas.append(dict(id=iid, sku=r['sku'], titulo=r['titulo'], status=r['status'], catalogo='sim' if r['catalogo'] else 'não',
                       frete_gratis='sim' if r['frete_gratis'] else 'não', estoque=r['estoque'], visitas30=vis, vendas30=ven,
                       custo=C, preco_hoje=r['preco_venda'], margem_hoje=m_hoje, grupo=g, acao=acao,
                       preco_proposto=preco, margem_proposta=marg, lucro_proposto=lucro,
                       p5=p5.get('preco'), p0=p0.get('preco'), ptw=ptw, disputa=st, vencedor=win.get('item_id'), preco_vencedor=win.get('price'),
                       vantagens_vencedor=', '.join(venc_ok), minhas_vantagens=', '.join(meus_ok), brechas=' | '.join(brecha)))

json.dump(linhas, open(S + 'refaz1212/escala_rel_1212.json', 'w'), ensure_ascii=False, indent=1)
c = collections.Counter(l['grupo'] for l in linhas)
for k, v in sorted(c.items(), key=lambda x: -x[1]): print(f'{v:4d}  {k}')

COLS = [('grupo', 'Grupo'), ('acao', 'Ação'), ('id', 'Anúncio'), ('sku', 'SKU'), ('titulo', 'Título'), ('catalogo', 'Catálogo'),
        ('frete_gratis', 'Frete grátis'), ('estoque', 'Estoque'), ('visitas30', 'Visitas 30 dias'), ('vendas30', 'Vendas 30 dias'),
        ('custo', 'Mercadoria (NF)'), ('preco_hoje', 'Preço hoje'), ('margem_hoje', 'Margem hoje %'),
        ('preco_proposto', 'Preço proposto'), ('margem_proposta', 'Margem no proposto %'), ('lucro_proposto', 'Lucro no proposto R$'),
        ('p5', 'Preço 5%'), ('p0', 'Preço 0% (empata)'), ('ptw', 'Preço p/ ganhar'), ('disputa', 'Situação catálogo'),
        ('vencedor', 'Vencedor'), ('preco_vencedor', 'Preço vencedor'), ('vantagens_vencedor', 'Vantagens do vencedor'),
        ('minhas_vantagens', 'Minhas vantagens'), ('brechas', 'Brechas')]
ORD = ['CATÁLOGO GANHA JÁ (5% OU MAIS)', 'CATÁLOGO GANHA COM FRETE GRÁTIS (BRECHA)', 'CATÁLOGO JÁ GANHA', 'PRÓPRIO PODE BAIXAR PARA 5%', 'CATÁLOGO SÓ ABAIXO DE 5%',
       'CATÁLOGO GANHA ABAIXO DE 5%', 'PRÓPRIO ABAIXO DE 5% (SOBE PARA 5%)', 'CATÁLOGO SEM CHANCE (NEM COM 0%)',
       'CATÁLOGO SEM PREÇO P/ GANHAR', 'SEM NOTA', 'PAUSADO']
wb = load_workbook(E + 'conta_anuncios_ml_1212.xlsx')
if 'Escala 5%' in wb.sheetnames: del wb['Escala 5%']
ws = wb.create_sheet('Escala 5%', 0)
ws.append([c[1] for c in COLS])
for c in ws[1]: c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
for l in sorted(linhas, key=lambda x: (ORD.index(x['grupo']) if x['grupo'] in ORD else 99, -(x['visitas30'] or 0))):
    ws.append([l.get(k) for k, _ in COLS])
NUM = {'custo', 'preco_hoje', 'margem_hoje', 'preco_proposto', 'margem_proposta', 'lucro_proposto', 'p5', 'p0', 'ptw', 'preco_vencedor'}
for i, (k, _) in enumerate(COLS, 1):
    ws.column_dimensions[get_column_letter(i)].width = 44 if k in ('titulo', 'brechas', 'acao') else (30 if k == 'grupo' else 13)
    if k in NUM:
        for row in ws.iter_rows(min_row=2, min_col=i, max_col=i):
            for c in row: c.number_format = '#,##0.00'
ws.freeze_panes = 'C2'; ws.auto_filter.ref = ws.dimensions
wb.save(E + 'conta_anuncios_ml_1212.xlsx')
print('planilha ok')
