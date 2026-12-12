# Só leitura: lê previsao_1212.json (gerado por previsao.py) e calcula
# 1) anúncios ativos com prejuízo por unidade e o teto do prejuízo (perda x estoque, estoque do SKU contado uma vez)
# 2) pedidos reais: lucro de 1 a 12/12 e unidades vendidas em 30 dias dos SKUs com prejuízo
import json, sys, collections
from datetime import datetime, timezone, timedelta
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0, S + 'refaz1212'); sys.path.insert(0, S)
import calc
D = json.load(open(S + 'refaz1212/previsao_1212.json'))
CF = {o['id']: o for o in json.load(open(S + 'refaz1212/custo_final_1212.json'))}
IT = {x['id']: x for x in D['itens']}
at = [x for x in IT.values() if x.get('status') == 'active']
R = {}
R['ativos'] = len(at)
R['ativos_com_nota'] = sum(1 for x in at if x['custo'])
R['ativos_sem_nota'] = sorted([(x['id'], x['sku'], x['estoque']) for x in at if not x['custo']], key=lambda t: t[1])
R['no_natal'] = sum(1 for x in at if any(p['id'] == 'P-MLB18407186' for p in x.get('promos', [])))
neg = [x for x in at if x['custo'] and x['pior_lucro'] < 0]
# User Product de cada anúncio ativo dos SKUs com prejuízo (o estoque do ML fica no User Product)
skus = {x['sku'] for x in neg}
irm = [x for x in at if x['sku'] in skus]
UP = {}
for k in range(0, len(irm), 20):
    r = calc.G('/items?ids=' + ','.join(x['id'] for x in irm[k:k + 20]) + '&attributes=id,user_product_id,available_quantity')
    for y in r if isinstance(r, list) else []:
        b = y.get('body') or {}
        UP[b.get('id')] = (b.get('user_product_id'), b.get('available_quantity'))
# pedidos
ped = [o for o in D['pedidos'] if o.get('status') in ('paid', 'partially_refunded')]
BRT = timezone(timedelta(hours=-3))
def dt(s): return datetime.fromisoformat(s).astimezone(BRT)
un30 = collections.Counter()
for o in ped:
    for l in o['order_items']:
        un30[l['item']['id']] += l['quantity']
teto = []
for s in sorted(skus):
    ls = [x for x in irm if x['sku'] == s]
    est = {UP.get(x['id'], (None, x['estoque']))[1] for x in ls}
    ups = {UP.get(x['id'], (None,))[0] for x in ls}
    perda = max(-x['pior_lucro'] for x in ls if x['custo'] and x['pior_lucro'] < 0)
    pior = min((x for x in ls if x['custo'] and x['pior_lucro'] < 0), key=lambda x: x['pior_lucro'])
    e = max(est)
    teto.append(dict(sku=s, anuncios_ativos=len(ls), anuncios_com_prejuizo=sum(1 for x in ls if x['pior_lucro'] < 0),
                     user_products=sorted(u for u in ups if u), estoques_lidos=sorted(est), estoque=e,
                     perda_unidade=round(perda, 2), preco_pior=pior['pior_preco'], anuncio_pior=pior['id'],
                     teto=round(perda * e, 2), vendidas_30d=sum(un30[x['id']] for x in ls)))
R['anuncios_com_prejuizo'] = len(neg)
R['teto'] = teto
R['teto_total'] = round(sum(t['teto'] for t in teto), 2)
# lucro real de 1 a 12/12 (pedidos pagos), API: sale_fee por unidade, frete do vendedor por envio
ini = datetime(2026, 12, 1, tzinfo=BRT)
dez = [o for o in ped if dt(o['date_created']) >= ini]
env = D['envios']; ja = set()
tot = collections.Counter(); sem = []
for o in dez:
    sid = str((o.get('shipping') or {}).get('id'))
    fr = 0.0
    if sid not in ja and sid in env and env[sid][0] is not None:
        fr = float(env[sid][0]); ja.add(sid)
    rec = sum(l['unit_price'] * l['quantity'] for l in o['order_items'])
    tar = sum((l.get('sale_fee') or 0) * l['quantity'] for l in o['order_items'])
    cs = [CF.get(l['item']['id'], {}) for l in o['order_items']]
    if all(c.get('st') == 'NOTA' and c.get('custo') for c in cs):
        mer = sum(c['custo'] * l['quantity'] for c, l in zip(cs, o['order_items']))
        lu = rec - tar - fr - 0.04 * rec - 0.65 - mer
        tot['pedidos'] += 1; tot['receita'] += rec; tot['tarifa'] += tar; tot['frete'] += fr
        tot['imposto'] += 0.04 * rec; tot['etiqueta'] += 0.65; tot['mercadoria'] += mer; tot['lucro'] += lu
    else:
        sem.append((o['id'], o['date_created'][:10], [l['item']['id'] for l in o['order_items']], round(rec, 2)))
        tot['sem_custo_pedidos'] += 1; tot['sem_custo_receita'] += rec
R['dez_status'] = collections.Counter(o.get('status') for o in D['pedidos'] if dt(o['date_created']) >= ini)
R['dez'] = {k: round(v, 2) for k, v in tot.items()}
R['dez_sem_custo'] = sem
R['parcial'] = [(o['id'], o['date_created'][:10], o.get('total_amount'), o.get('paid_amount')) for o in D['pedidos'] if o.get('status') == 'partially_refunded']
json.dump(R, open(S + 'refaz1212/previsao_analise_1212.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in R.items() if k not in ('ativos_sem_nota', 'teto', 'dez_sem_custo')}, ensure_ascii=False, default=str))
for t in teto: print(t)
print('sem nota (ativos):', len(R['ativos_sem_nota']))
print('pedidos dez sem custo:', sem)
