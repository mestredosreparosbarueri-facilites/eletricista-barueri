# Custo final de cada anúncio ML SÓ pela nota (regra Paulo 12/12: "o que vale é a nota").
# Parte do resultado do match2 (casamento por GTIN / composição Bling / linha da NF) e aplica:
#  1) correções de erro encontradas na revisão (unidade da NF, produto errado);
#  2) mapa manual revisado para os anúncios que o match2 não casou (componente da NF x quantidade).
# Só leitura: não grava em ML, Bling, FluxoPro.
import os, json, re, collections
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
os.chdir(S)
E = '/home/user/eletricista-barueri/entregas/custos-nf/'
L = lambda f: json.load(open(f))
CO = L(E + 'custo_oficial.json')
R = L('refaz1212/custos_nf_anuncios.json')
ML = {i['id']: i for i in L('refaz1212/ml_itens.json')}

# custo unitário pela nota, por chave (EAN ou fornecedor:código)
TEK = 6.884  # compra ML pedido 2000020139194710 (11/12/2026): 5 x "10 Colas Tekbond 793 20g" a 68,84, frete 0
FIX = {  # unidade da NF corrigida (a NF diz a embalagem)
    '7892183700999': (3.65 / 100, 'NF 1073269: PARAF.DRYWAL/AGULHA 35X25 vendido por CE (cento) a 3,65 = 0,0365 a unidade'),
    '7898937188099': (16.9 / 1000, 'NF 1064948: BUCHA USAF C/ANEL 06 C/1000 (pacote de 1000) a 16,90 = 0,0169 a unidade'),
}
def un(k):
    if k == 'TEKBOND':
        return TEK, 'compra ML 2000020139194710 de 11/12: Tekbond 793 20g a 6,884'
    if k in FIX:
        return FIX[k]
    v = CO[k]
    return v['custo_oficial'], f"NF {v['fonte_nf']} ({v['fonte_data'][8:10]}/{v['fonte_data'][5:7]}): {v['desc']} a {v['custo_oficial']:.4g}" + (f" (embalagem /{v['fator_emb']})" if v['fator_emb'] > 1 else '')

# chaves usadas
INT1 = '7898577536632'; TOM10 = '7898577536762'; TOM20 = '7898577536991'; INT2 = '7898577536700'; TOM2 = '7898577536793'
CXA = 'BARUERI ATACADISTA:32577'; FITA_PRETA = 'BARUERI ATACADISTA:24198'; FITA_BRANCA = 'BARUERI ATACADISTA:24193'
CHAVE_SALDAO = 'BARUERI ATACADISTA:69657'; BUCHA6 = '7898937188099'; PARAF40 = '7899447152822'
APLIC = '7898762675658'; PU40 = '7896480690519'; ESTIL = '7898638308628'; NIVEL = '7897186075846'; VHB = '7891040364183'
LUCONI = '7894061002065'; CHAVE_LAV = '7891638069247'

def comp(*pares):
    return [(k, q) for k, q in pares]

# mapa por SKU: lista de (chave, qtd) | ('SEM', motivo) ; alerta opcional
M = {}
A = {}  # alertas por SKU
for n in (1, 3, 5, 10):
    M[f'KIT-S{n}-1112'] = comp((INT1, n), (TOM10, n), (CXA, 2 * n), (FITA_PRETA, 1))
    M[f'KIT-T{n}-1112'] = comp((INT1, n), (TOM20, n), (CXA, 2 * n), (FITA_PRETA, 1))
    M[f'KIT-D{n}-1112'] = comp((INT2, n), (TOM2, n), (CXA, 2 * n), (FITA_PRETA, 1))
    A[f'KIT-D{n}-1112'] = 'nas notas só achei 1 conjunto 2INT.SIMPLES comprado (NF 1040274) — conferir estoque físico'
M['MDR074'] = comp(('7898638307928', 1)); A['MDR074'] = 'a NF é por cartela C/4 (4 pilhas) = 1 anúncio'
M['Eda8UN'] = comp(('7895315010324', 1))
M['MDR 6 CO EDA'] = comp(('7895315010348', 1))
M['MDR059'] = comp(('6941556248840', 1))
M['MDR026'] = comp(('7898577537615', 1))
M['MDR039'] = comp(('7898577537660', 1))
M['MDR029'] = comp(('7898577537653', 1))
M['MDR052'] = comp(('7898577537684', 1))
M['MDR022'] = comp(('7898577540332', 1))
M['MDR031'] = comp((NIVEL, 1))
M['MDR035'] = comp(('BARUERI ATACADISTA:29615', 1))
M['MDR040'] = comp(('7899269593070', 1)); A['MDR040'] = 'GTIN do Bling (MDR040) = GTIN da NF'
M['MDR024'] = comp(('7899612795120', 1)); A['MDR024'] = 'EAN do anúncio (7899612728821) ≠ EAN da NF; descrição igual (Sparta digital 12-220V)'
M['MDR054'] = comp(('7891638066147', 1)); A['MDR054'] = 'anúncio diz marca Sparta; a NF é Starfer 140 mm — conferir a peça'
M['MDR017'] = comp(('6941556245993', 1))
M['MDR014'] = comp(('6941556246051', 1))
M['Jom8un'] = comp(('7892183048183', 1))
M['MDR9067'] = comp((TOM10, 1))
M['MDR9071'] = comp(('7898638303074', 1))
M['MDR9072'] = comp(('7898638302671', 1))
M['MDR9073'] = comp(('7898638302695', 1))
M['MDR9070'] = comp(('7898638303067', 1))
M['MDR9066'] = comp((TOM20, 1))
M['MDR9062'] = comp(('7898195643552', 1))
M['MDR060'] = comp((FITA_BRANCA, 10))
for n in (3, 5, 10):
    M[f'MDR051-K{n}'] = comp((CXA, n))
M['MDR007'] = comp(('7898641158135', 1))
M['MDR011'] = comp(('7898948766682', 1))
M['MDR050'] = comp(('7899269518660', 1))
M['MDR049'] = comp(('7898638305061', 1))
M['MDR053'] = comp(('7897801301817', 1))
M['MDR066'] = comp(('7898638303814', 1)); A['MDR066'] = 'GTIN do Bling (MDR066) = GTIN da NF'
for n in (10, 20, 50, 100):
    M[f'MDR-K6BP-{n}'] = comp((BUCHA6, n), (PARAF40, n))
M['CHSALDAO-FE3'] = comp((CHAVE_SALDAO, 3))
M['CHSALDAO-PH3A'] = comp((CHAVE_SALDAO, 3))
M['CHSALDAO-PH4'] = comp((CHAVE_SALDAO, 4))
# kits PU (composição do arquivo mdr_run/kitpu.json e Bling): aplicador + n PU40 + jogo 3 chaves (+ estilete)
M['KIT-P1-1112'] = comp((APLIC, 1), (PU40, 2), (CHAVE_SALDAO, 3))
M['KIT-P2-1112'] = comp((APLIC, 1), (PU40, 3), (CHAVE_SALDAO, 3))
M['KIT-P3-1112'] = comp((APLIC, 1), (PU40, 3), (CHAVE_SALDAO, 3), (ESTIL, 1))
M['KIT-P4-1112'] = comp((APLIC, 1), (PU40, 5), (CHAVE_SALDAO, 3))
M['KIT-P5-1112'] = comp((APLIC, 1), (PU40, 5), (CHAVE_SALDAO, 3), (ESTIL, 1))
M['KIT-N1-1112'] = comp((NIVEL, 1), (VHB, 1), (BUCHA6, 50), (PARAF40, 50), (ESTIL, 1)); A['KIT-N1-1112'] = 'estilete = Ranger 18 mm (o mesmo dos kits P3/P5)'
M['KIT-B2-1112'] = comp((BUCHA6, 100), (PARAF40, 100), (CHAVE_SALDAO, 3))
# Tekbond 793 20g: compra ML de 11/12 (a mais recente)
for sku, n in (('MDR034', 3), ('MDR032', 10), ('MDR038', 5)):
    M[sku] = comp(('TEKBOND', n))
# B&D sobrepor 18W sem GTIN (pausados): a única NF B&D sobrepor 18W é 3000K
M['BD18SOB'] = comp(('7898638303814', 1)); A['BD18SOB'] = 'anúncio não diz a cor (3000K/6500K); a NF é 3000K'

SEM = {
    'MDR079': 'Sifão Flex Brasil: nenhuma nota (EAN 7898941713492 não está nas 30 NF nem nas compras ML)',
    '2': 'Sifão Flex Brasil: nenhuma nota',
    'MDR006': 'Conjunto Radial Pollar paralelo + tomada: nenhuma nota (as notas Pollar são só placas)',
    'MDR063': 'Conjunto Radial Pollar paralelo + tomada: nenhuma nota',
    'MDR072': 'Elitek ED6 32A 6kA: a nota tem só Elitek 2P 32A 3kA (outro produto)',
    'MDR081': 'Lâmpada Mundilux 15W: nenhuma nota',
    'MDR012': 'Quadro Ilumi (EAN 7898493991546): nenhuma nota',
    'MDR002': 'Luminária Elgin 24W: nenhuma nota',
    'MDR061': 'Plafon Alut 18W: nenhuma nota',
    'MDR013': 'Elitek monopolar "10A a 63A" num anúncio só: não dá para saber qual amperagem sai',
    'MDR080': 'Adaptador Luster EAN 7898018513369: não está em nenhuma nota (notas: Luster 2042 2P a 3,35 e 2044 2P+T a 4,75)',
    'MDR080-K3': 'Adaptador Luster EAN 7898018513369: não está em nenhuma nota (notas: 2042 a 3,35 e 2044 a 4,75)',
    'KIT-RADIAL-4X2': 'Composição indefinida: anúncio promete "4 unidades" (interruptor simples e duplo + tomadas) por R$15,89',
    'KIT-H1-1112': 'Falta nota do veda rosca Gool Firlon (sifão Luconi 11,20 + chave lavatório 16,90 + 3 chaves 2,97 têm nota = 31,07)',
    'KIT-H2-1112': 'Falta nota do sifão Flex Brasil e do veda rosca Gool Firlon (chave lavatório 16,90 + 3 chaves 2,97 têm nota)',
    'KIT-Q1-1112': 'Falta nota do quadro 2 DIN (as outras peças têm nota = 24,74)',
    'STECK-2P-20A': 'Steck 2P 20A: nenhuma nota (Martins tem 2P 6/10/16/32/40/50/63A)',
}
for a in ('2P-20A', '1P-16A', '1P-6A', '2P-63A', '2P-50A', '2P-6A', '1P-63A', '1P-20A', '1P-50A'):
    SEM['ELITEK-' + a] = f'Elitek {a}: nenhuma nota (NF 1040274 tem só 1P 10/25/32/40A e 2P 10/16/25/32/40A, 1 peça cada)'
for p in ('PLAY18S65', 'PLAY18S30', 'PLAY12S30', 'PLAY18E30', 'PLAY24S30', 'PLAY24E30'):
    SEM[p] = f'{p}: nenhuma nota com este GTIN (as notas PLAY são só 6500K: SOB 12W, EMB 18W, EMB 24W, SOB 24W)'
SEM['BD18EMB-3791'] = 'B&D embutir 18W EAN 7898638303791: não está em nenhuma nota (a NF B&D 18W é 7898638303814)'
SEM['GREEN'] = 'Torneira Green Faucet: nenhuma nota'

def sku_of(x):
    for a in x.get('attributes', []):
        if a['id'] == 'SELLER_SKU':
            return (a.get('value_name') or '').strip()
    return (x.get('seller_custom_field') or '').strip()

def regra(r):
    """devolve (lista de componentes) ou ('SEM', motivo) ou None (fica o match2)"""
    x = ML[r['id']]; s = sku_of(x); t = x['title'].lower(); g = r.get('gtin') or ''
    pref = re.sub(r'-K\d+$', '', s)
    m = re.match(r'^(PLAY\d+[SE]\d+)-K(\d+)$', s)
    if m and m.group(1) in SEM:
        return ('SEM', SEM[m.group(1)])
    if s in SEM:
        return ('SEM', SEM[s])
    if s == '1' and 'green faucet' in t:
        return ('SEM', SEM['GREEN'])
    if s == '1' and 'luster' in t:
        return ('SEM', SEM['MDR080'])
    if s == '1' and 'black+decker' in t and 'embutir' in t and g == '7898638303791':
        return ('SEM', SEM['BD18EMB-3791'])
    if s == '1' and 'black+decker' in t and 'sobrepor' in t:
        return M['BD18SOB'], A['BD18SOB']
    if s in M:
        return M[s], A.get(s, '')
    return None

out = []
for r in R:
    x = ML[r['id']]; s = sku_of(x)
    o = dict(id=r['id'], status=x['status'], titulo=x['title'], sku=s, gtin=r.get('gtin'), qtd=r['qtd'],
             custo=None, st='SEM NOTA', fonte='', alerta='', origem='match2')
    rg = regra(r)
    f = r.get('fonte') or ''
    if rg is None:
        # mantém o match2, com 2 correções
        if r['st'] == 'NOTA':
            o.update(custo=r['custo'], st='NOTA', fonte=f)
            if 'AGULHA 35X25' in f:
                c, fx = un('7892183700999'); o.update(custo=round(c * r['qtd'], 2), fonte=fx + f' x{r["qtd"]}', origem='corrigido')
            if 'conferência anterior' in f and (r.get('gtin') or '').startswith('789') and r.get('gtin') not in {v['ean'] for v in CO.values()}:
                o.update(custo=None, st='SEM NOTA', fonte='', alerta='antes casado com nota de OUTRO produto (cor/potência diferente); GTIN do anúncio não está em nenhuma nota', origem='corrigido')
            if 'PREGO NEWFIX' in f:
                o['alerta'] = 'NF vende prego por kg (12,80/kg); a conta por unidade usa 200 pregos/kg (número do FluxoPro, não está na nota)'
        else:
            o.update(alerta='não achei nota (nem por GTIN, nem pelo nome)')
    elif rg[0] == 'SEM':
        o.update(alerta=rg[1], origem='mapa')
    else:
        comps, al = rg
        tot = 0; fs = []
        for k, q in comps:
            c, fx = un(k); tot += c * q; fs.append(f'{q} x {fx}')
        o.update(custo=round(tot, 2), st='NOTA', fonte=' + '.join(fs), alerta=al, origem='mapa')
        o['qtd'] = sum(q for _, q in comps) if len(comps) == 1 else o['qtd']
    out.append(o)

json.dump(out, open('refaz1212/custo_final_1212.json', 'w'), ensure_ascii=False, indent=1)
c = collections.Counter((o['st'], o['status']) for o in out)
print(c)
print('com alerta', sum(1 for o in out if o['alerta'] and o['st'] == 'NOTA'))
for o in out:
    if o['st'] == 'SEM NOTA':
        print('SEM', o['id'][3:], o['status'][:1], '|', o['titulo'][:50].ljust(50), '|', o['sku'][:16].ljust(16), '|', o['alerta'][:110])
