# Só leitura (nada é gravado no ML). Pergunta do Paulo 12/12: "qual a previsão de prejuízo?"
# 1) Lucro por unidade de cada anúncio ATIVO, pela API (tarifa listing_prices + frete shipping_options/free)
#    + 4% + 0,65 + mercadoria da NF (custo_final_1212.json), em cada preço que vai valer:
#    preço base e preço de cada promoção iniciada/pendente (Natal P-MLB18407186 de 13 a 24/12).
# 2) Teto do prejuízo: perda por unidade x estoque do ML, por SKU (estoque do mesmo SKU contado uma vez).
# 3) Pedidos reais (API): lucro de 1 a 12/12 e vendas dos últimos 30 dias de cada anúncio.
import json, sys, collections, time
from concurrent.futures import ThreadPoolExecutor
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0, S + 'refaz1212'); sys.path.insert(0, S)
import calc
U = calc.U
INI_NATAL = '2026-12-13T00:00:00-03:00'
CF = {o['id']: o for o in json.load(open(S + 'refaz1212/custo_final_1212.json'))}

def item(i):
    it = calc.G(f'/items/{i}?attributes=id,title,price,status,available_quantity,listing_type_id,category_id,shipping,catalog_listing')
    if not isinstance(it, dict) or 'id' not in it:
        return dict(id=i, erro=str(it)[:200])
    c = CF[i]
    o = dict(id=i, sku=c['sku'], titulo=it.get('title'), status=it.get('status'), estoque=it.get('available_quantity'),
             custo=c['custo'] if c['st'] == 'NOTA' else None, custo_st=c['st'], custo_fonte=c.get('fonte'),
             base=it.get('price'), frete_gratis=bool((it.get('shipping') or {}).get('free_shipping')),
             catalogo=bool(it.get('catalog_listing')))
    if it.get('status') != 'active':
        return o
    pm = calc.G(f'/seller-promotions/items/{i}?app_version=v2')
    if not isinstance(pm, list):
        o['erro_promo'] = str(pm)[:200]; pm = []
    o['promos'] = [dict(id=x.get('id'), tipo=x.get('type'), status=x.get('status'), preco=x.get('price'),
                        inicio=x.get('start_date'), fim=x.get('finish_date'))
                   for x in pm if x.get('status') in ('started', 'pending')]
    lt, cat, fg = it['listing_type_id'], it['category_id'], o['frete_gratis']
    C = o['custo']
    # preços que valem a partir de 13/12 00:00: o base e cada promoção que termina depois disso
    precos = [('base', o['base'])]
    for p in o['promos']:
        if p['preco'] and (p['fim'] or '9999') > INI_NATAL:
            precos.append((f"{p['tipo']} {p['id']} {p['status']}", p['preco']))
    o['contas'] = []
    for nome, p in precos:
        k = calc.conta(p, C, i, lt, cat, fg)
        o['contas'].append(dict(preco_de=nome, preco=k['preco'], tarifa=k['tarifa'], frete=k['frete'], imposto=k['imposto'],
                                etiqueta=k['etiqueta'], mercadoria=k['mercadoria'], lucro=k['lucro'], margem=k['margem_merc']))
    if C:
        o['pior_lucro'] = min(x['lucro'] for x in o['contas'])
        o['pior_preco'] = min(o['contas'], key=lambda x: x['lucro'])['preco']
    return o

def pedidos():
    out, off = [], 0
    while True:
        r = calc.G(f'/orders/search?seller={U}&order.date_created.from=2026-11-12T00:00:00.000-03:00'
                   f'&order.date_created.to=2026-12-12T23:59:59.000-03:00&sort=date_asc&limit=50&offset={off}')
        res = r.get('results', []) if isinstance(r, dict) else []
        out += res; off += 50
        if not res or off >= (r.get('paging') or {}).get('total', 0):
            break
    return out

def custo_envio(sid):
    j = calc.G(f'/shipments/{sid}/costs')
    if not isinstance(j, dict) or 'err' in j:
        return None, str(j)[:120]
    s = [x for x in (j.get('senders') or []) if str(x.get('user_id')) == str(U)]
    return (s[0].get('cost') if s else 0), None

if __name__ == '__main__':
    ids = list(CF)
    with ThreadPoolExecutor(4) as ex:
        itens = list(ex.map(item, ids))
    ped = pedidos()
    envios = {}
    for o in ped:
        sid = (o.get('shipping') or {}).get('id')
        if o.get('status') == 'paid' and sid and sid not in envios:
            envios[sid] = custo_envio(sid)
    json.dump(dict(itens=itens, pedidos=ped, envios={str(k): v for k, v in envios.items()}),
              open(S + 'refaz1212/previsao_1212.json', 'w'), ensure_ascii=False, indent=1)
    print('itens', len(itens), 'erros', sum(1 for x in itens if 'erro' in x or 'erro_promo' in x),
          'pedidos', len(ped), collections.Counter(o.get('status') for o in ped), 'envios', len(envios),
          'erros envio', sum(1 for v in envios.values() if v[1]))
