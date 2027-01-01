# Aplica o lote de escala (ordem do Paulo 12/12: piso 5% sobre a mercadoria, "vamos agir").
# Só anúncios SEM cupom/promoção ativa. Guarda o preço de antes para desfazer. Confere cada um pela API depois.
import json, sys, time, requests
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E = '/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0, S); import mltok
A = 'https://api.mercadolibre.com'
H = {'Authorization': 'Bearer ' + mltok.env['ML_TOKEN']}
L = {l['id']: l for l in json.load(open(S + 'refaz1212/escala_rel_1212.json'))}
P = json.load(open(S + 'refaz1212/promos_1212.json'))
ativo = {i for i, p in P.items() if isinstance(p, list) and any(x['status'] == 'started' for x in p)}
GR = {'CATÁLOGO GANHA JÁ (5% OU MAIS)', 'CATÁLOGO GANHA COM FRETE GRÁTIS (BRECHA)', 'PRÓPRIO PODE BAIXAR PARA 5%',
      'PRÓPRIO ABAIXO DE 5% (SOBE PARA 5%)', 'CATÁLOGO GANHA ABAIXO DE 5%'}
lote = [l for l in L.values() if l['grupo'] in GR and l['id'] not in ativo and l['preco_proposto']]
log = []
for l in lote:
    i = l['id']; novo = round(l['preco_proposto'], 2)
    it = requests.get(f'{A}/items/{i}?attributes=id,price,status,shipping', headers=H, timeout=30).json()
    antes = it.get('price'); fg_antes = (it.get('shipping') or {}).get('free_shipping')
    reg = dict(id=i, sku=l['sku'], grupo=l['grupo'], antes=antes, frete_gratis_antes=fg_antes, novo=novo,
               margem_nova=l['margem_proposta'], lucro_novo=l['lucro_proposto'])
    if it.get('status') != 'active' or antes is None or abs(antes - l['preco_hoje']) > 0.011:
        reg['pulado'] = f'preço ou status mudou desde a conta (agora {antes}, {it.get("status")})'; log.append(reg); continue
    body = {'price': novo}
    r = requests.put(f'{A}/items/{i}', headers=H, json=body, timeout=30)
    reg['http_preco'] = r.status_code
    if r.status_code >= 300: reg['erro'] = r.text[:250]
    if l['grupo'] == 'CATÁLOGO GANHA COM FRETE GRÁTIS (BRECHA)' and r.status_code < 300:
        r2 = requests.put(f'{A}/items/{i}', headers=H, json={'shipping': {'mode': 'me2', 'free_shipping': True}}, timeout=30)
        reg['http_frete'] = r2.status_code
        if r2.status_code >= 300: reg['erro_frete'] = r2.text[:250]
    log.append(reg); time.sleep(0.25)
time.sleep(5)
for reg in log:
    if 'pulado' in reg: continue
    it = requests.get(f'{A}/items/{reg["id"]}?attributes=id,price,status,shipping', headers=H, timeout=30).json()
    reg['preco_conferido'] = it.get('price'); reg['frete_gratis_conferido'] = (it.get('shipping') or {}).get('free_shipping')
    reg['ok'] = abs((it.get('price') or 0) - reg['novo']) < 0.011
json.dump(log, open(E + 'log_precos_escala_1212.json', 'w'), ensure_ascii=False, indent=1)
print('lote', len(lote), 'ok', sum(1 for r in log if r.get('ok')), 'pulados', sum(1 for r in log if 'pulado' in r),
      'erros', sum(1 for r in log if r.get('erro') or r.get('erro_frete')))
for r in log:
    if not r.get('ok'): print(r['id'], r['sku'], r.get('pulado') or r.get('erro') or r.get('erro_frete') or ('conferido ' + str(r.get('preco_conferido'))))
