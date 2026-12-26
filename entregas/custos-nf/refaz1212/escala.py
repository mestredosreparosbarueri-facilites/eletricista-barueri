# Escala (só leitura): preço com 5% e com 0% sobre a mercadoria, disputa de catálogo com brecha de faixa de frete,
# visitas e vendas de 30 dias, elegibilidade de catálogo dos anúncios próprios.
import json, math, sys, threading
from concurrent.futures import ThreadPoolExecutor
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0, S + 'refaz1212')
import calc
R = json.load(open(S + 'refaz1212/calc_1212.json'))
LOCK = threading.Lock()

def p_alvo(C, iid, lt, cat, fg, pa):
    alvo = pa * C
    for a, b in zip(calc.BOUNDS, calc.BOUNDS[1:]):
        p = a
        for _ in range(10):
            fgx = bool(fg or p >= 79)
            f, pct, fx = calc.fee(p, lt, cat); fr = calc.frete(iid, p, fgx)
            ps = math.ceil(round((C + alvo + calc.ETQ + fr + fx) / (1 - pct - calc.IMP) * 100, 6)) / 100
            if ps <= p + 1e-9: break
            if ps >= b - 1e-9: p = None; break
            p = ps
        else:
            p = None
        if p is None: continue
        c = calc.conta(p, C, iid, lt, cat, fg); k = 0
        while c['lucro_raw'] < alvo - 1e-9 and k < 30 and round(p + 0.01, 2) < b:
            p = round(p + 0.01, 2); c = calc.conta(p, C, iid, lt, cat, fg); k += 1
        if c['lucro_raw'] >= alvo - 1e-9:
            c['faixa'] = f'{a:.2f} a {b - 0.01:.2f}'
            return c
    return None

def um(r):
    iid = r['id']; o = dict(id=iid)
    try:
        v = calc.G(f'/items/{iid}/visits/time_window?last=30&unit=day')
        o['visitas30'] = v.get('total_visits') if isinstance(v, dict) else None
        C = r.get('custo'); lt, cat, fg = r['tipo'], r['categoria'], r['frete_gratis']
        if C:
            o['p5'] = p_alvo(C, iid, lt, cat, fg, 0.05)
            o['p0'] = p_alvo(C, iid, lt, cat, fg, 0.0)
            if o['p5'] and o['p5']['preco'] < 79:
                o['p5_outro_frete'] = p_alvo(C, iid, lt, cat, not fg, 0.05)
        if r['catalogo'] and r['status'] == 'active':
            w = calc.G(f'/items/{iid}/price_to_win?siteId=MLB&version=v2')
            o['ptw_raw'] = w
            ptw = w.get('price_to_win') if isinstance(w, dict) else None
            if C and ptw:
                cands = sorted({round(ptw, 2)} | {round(b - 0.01, 2) for b in calc.BOUNDS if 12.51 <= b - 0.01 < ptw})
                contas = [calc.conta(x, C, iid, lt, cat, fg) for x in cands]
                o['no_ptw'] = calc.conta(ptw, C, iid, lt, cat, fg)
                o['melhor_ganhar'] = max(contas, key=lambda c: c['lucro_raw'])
        else:
            e = calc.G(f'/items/{iid}/catalog_listing_eligibility')
            o['eleg_raw'] = e
    except Exception as ex:
        o['erro'] = repr(ex)[:300]
    return o

with ThreadPoolExecutor(8) as ex:
    OUT = list(ex.map(um, R))

# vendas de 30 dias (pedidos não cancelados), por anúncio
vend = {}; off = 0; tot = None
while True:
    j = calc.G(f'/orders/search?seller={calc.U}&order.date_created.from=2026-11-12T00:00:00.000-03:00&order.date_created.to=2026-12-12T23:59:59.000-03:00&limit=50&offset={off}')
    tot = j['paging']['total']
    for od in j['results']:
        if od.get('status') == 'cancelled': continue
        for it in od.get('order_items', []):
            k = it['item']['id']; vend[k] = vend.get(k, 0) + it.get('quantity', 0)
    off += 50
    if off >= tot: break
json.dump(dict(itens=OUT, vendas30=vend, pedidos30=tot), open(S + 'refaz1212/escala_1212.json', 'w'), ensure_ascii=False, indent=1)
print('FIM', len(OUT), 'erros', sum(1 for o in OUT if 'erro' in o), 'pedidos30', tot, 'itens vendidos', len(vend), flush=True)
