# Conta de cada anúncio ML pela API (só leitura). Regra do Paulo:
#   lucro = preço - tarifa ML (API) - frete do vendedor (API) - 4% imposto - 0,65 etiqueta/embalagem - mercadoria (NOTA)
#   margem = lucro / (mercadoria + imposto + 0,65 embalagem/etiqueta)   (Paulo 13/12/2026: "A margem tem que ser sempre sobre
#            a mercadoria + impostos + embalagem e etiqueta, taxas das plataformas não interessa"; tarifa e frete ficam FORA da base)
#   preço alvo m = ((mercadoria + 0,65) x (1 + m) + frete + tarifa fixa) / (1 - %tarifa - 4% x (1 + m))
#   (até 12/12 a base era só a mercadoria: campo margem_merc, mantido para histórico)
import os, sys, json, time, math, threading
from concurrent.futures import ThreadPoolExecutor
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
os.chdir(S); sys.path.insert(0, S)
import mltok
U = '3345968017'
TOK = {'t': mltok.env['ML_TOKEN']}
LOCK = threading.Lock()
CF = json.load(open('refaz1212/custo_final_1212.json'))
IMP, ETQ, ALVO = 0.04, 0.65, 0.10

def G(path):
    for k in range(5):
        j = mltok.get(path, TOK['t'])
        if isinstance(j, dict) and j.get('err') == 401:
            with LOCK:
                TOK['t'], _ = mltok.tok()
            continue
        if isinstance(j, dict) and j.get('err') in (429, 500, 502, 503, 504):
            time.sleep(1.5 * (k + 1)); continue
        return j
    return j

FEE, FR = {}, {}
def fee(p, lt, cat):
    k = (round(p, 2), lt, cat)
    if k not in FEE:
        j = G(f'/sites/MLB/listing_prices?price={p:.2f}&listing_type_id={lt}&category_id={cat}')
        if isinstance(j, list):
            j = [x for x in j if x.get('listing_type_id') == lt][0]
        d = j['sale_fee_details']
        FEE[k] = (j['sale_fee_amount'], (d.get('percentage_fee') or 0) / 100, d.get('fixed_fee') or 0)
    return FEE[k]

def frete(iid, p, fg):
    k = (iid, round(p, 2), fg)
    if k not in FR:
        j = G(f'/users/{U}/shipping_options/free?item_id={iid}&item_price={p:.2f}&free_shipping={"true" if fg else "false"}')
        FR[k] = j['coverage']['all_country']['list_cost']
    return FR[k]

BOUNDS = [12.51, 19.00, 49.00, 79.00, 100.00, 120.00, 150.00, 200.00, 300.00, 500.00, 1000.00, 5000.00, 100000.00]
PISO = 12.51   # Paulo 12/12/2026: piso R$ 12,51 (API: tarifa fixa 0 a partir de 12,51); antes 12,99 (regra de 28/11)

def conta(p, C, iid, lt, cat, fg):
    fgx = bool(fg or p >= 79)          # a partir de R$ 79 o frete gratis e obrigatorio
    f, pct, fx = fee(p, lt, cat); fr = frete(iid, p, fgx)
    l = p - f - fr - IMP * p - ETQ - (C or 0)
    bm = (C or 0) + IMP * p + ETQ      # base da margem (Paulo 13/12/2026): mercadoria + imposto + embalagem/etiqueta
    return dict(preco=round(p, 2), frete_gratis=fgx, tarifa=round(f, 2), pct_tarifa=round(pct * 100, 2), tarifa_fixa=fx,
                frete=fr, imposto=round(IMP * p, 2), etiqueta=ETQ, mercadoria=round(C, 2) if C else None,
                lucro=round(l, 2) if C else None, lucro_raw=l if C else None,
                base_margem=round(bm, 2) if C else None, margem=round(100 * l / bm, 1) if C else None,
                margem_merc=round(100 * l / C, 1) if C else None)

def preco_alvo(C, iid, lt, cat, fg):
    """Menor preco (centavo) com lucro >= ALVO x (mercadoria + imposto + embalagem/etiqueta) (Paulo 13/12/2026),
    pelas faixas de tarifa/frete da API. Tarifa e frete da plataforma ficam fora da base da margem."""
    alvo_p = lambda pp: ALVO * (C + IMP * pp + ETQ)
    for a, b in zip(BOUNDS, BOUNDS[1:]):
        p = a
        for _ in range(10):
            fgx = bool(fg or p >= 79)
            f, pct, fx = fee(p, lt, cat); fr = frete(iid, p, fgx)
            ps = math.ceil(round(((C + ETQ) * (1 + ALVO) + fr + fx) / (1 - pct - IMP * (1 + ALVO)) * 100, 6)) / 100
            if ps <= p + 1e-9: break            # p ja fecha a conta nesta faixa
            if ps >= b - 1e-9: p = None; break  # nao fecha nesta faixa: vai para a proxima
            p = ps
        else:
            p = None
        if p is None: continue
        c = conta(p, C, iid, lt, cat, fg); k = 0
        while c['lucro_raw'] < alvo_p(c['preco']) - 1e-9 and k < 30 and round(p + 0.01, 2) < b:
            p = round(p + 0.01, 2); c = conta(p, C, iid, lt, cat, fg); k += 1
        if c['lucro_raw'] >= alvo_p(c['preco']) - 1e-9:
            c['faixa'] = f'{a:.2f} a {b - 0.01:.2f}'
            c['abaixo_piso'] = c['preco'] < PISO
            return c
    return None

def um(o):
    iid = o['id']
    it = G(f'/items/{iid}?attributes=id,title,price,listing_type_id,category_id,shipping,catalog_listing,status,available_quantity,sold_quantity,catalog_product_id,original_price')
    sp = G(f'/items/{iid}/sale_price?context=channel_marketplace')
    fg = bool(it['shipping'].get('free_shipping'))
    lt, cat, p = it['listing_type_id'], it['category_id'], it['price']
    pv = sp.get('amount') if isinstance(sp, dict) and sp.get('amount') else p   # preço de venda com promoção ativa
    r = dict(id=iid, titulo=it['title'], status=it['status'], sku=o['sku'], tipo=lt, categoria=cat, frete_gratis=fg,
             catalogo=bool(it.get('catalog_listing')), estoque=it.get('available_quantity'), vendidos=it.get('sold_quantity'),
             preco_lista=p, preco_venda=pv, promo=(sp.get('metadata') or {}).get('promotion_type') if isinstance(sp, dict) else None,
             modo_envio=it['shipping'].get('mode'), logistica=it['shipping'].get('logistic_type'),
             custo_st=o['st'], custo=o['custo'], custo_fonte=o['fonte'], custo_alerta=o['alerta'])
    C = o['custo']
    if C:
        r['atual'] = conta(pv, C, iid, lt, cat, fg)
        r['p10'] = preco_alvo(C, iid, lt, cat, fg)
        if r['p10'] and r['p10']['preco'] < 79:
            r['p10_outro_frete'] = preco_alvo(C, iid, lt, cat, not fg)
    else:
        r['atual'] = conta(pv, None, iid, lt, cat, fg)
    if r['catalogo'] and it['status'] == 'active':
        w = G(f'/items/{iid}/price_to_win?siteId=MLB&version=v2')
        if isinstance(w, dict) and 'err' not in w:
            win = w.get('winner') or {}
            r['disputa'] = dict(status=w.get('status'), preco_ganhar=w.get('price_to_win'), vencedor=win.get('item_id'),
                                preco_vencedor=win.get('price'), boosts=[b.get('id') for b in (win.get('boosts') or []) if b.get('status') == 'boosted'],
                                meus_boosts=[b.get('id') for b in (w.get('boosts') or []) if b.get('status') == 'boosted'])
            ptw = w.get('price_to_win')
            if C and ptw:
                r['disputa']['conta_no_preco_ganhar'] = conta(ptw, C, iid, lt, cat, fg)
        else:
            r['disputa'] = dict(erro=str(w)[:200])
    return r

out = []
done = [0]
def run(o):
    try:
        r = um(o)
    except Exception as e:
        r = dict(id=o['id'], erro=repr(e)[:300])
    with LOCK:
        out.append(r); done[0] += 1
        if done[0] % 25 == 0:
            print(done[0], 'de', len(CF), flush=True)
            json.dump(out, open('refaz1212/calc_1212.json', 'w'), ensure_ascii=False, indent=1)
    return r

if __name__ == '__main__':
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(run, CF))
    json.dump(out, open('refaz1212/calc_1212.json', 'w'), ensure_ascii=False, indent=1)
    print('FIM', len(out), 'erros', sum(1 for r in out if 'erro' in r), flush=True)
