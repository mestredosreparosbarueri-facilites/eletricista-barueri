# Conta extra (só leitura): margem no preço de ANTES de 11-12/12 e margem com o cupom de 10% nos 37 da tarefa das 00:20.
import json, sys
S = '/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0, S + 'refaz1212')
import calc
REL = {l['id']: l for l in json.load(open(S + 'refaz1212/relatorio_1212.json'))}
CALC = {r['id']: r for r in json.load(open(S + 'refaz1212/calc_1212.json'))}
out = dict(antes={}, cupom={})
for i, l in REL.items():
    r = CALC.get(i) or {}
    if 'erro' in r or not r: continue
    C = r.get('custo'); fg = r['frete_gratis']; lt, cat = r['tipo'], r['categoria']
    if l.get('preco_antes_1112') and C:
        out['antes'][i] = calc.conta(l['preco_antes_1112'], C, i, lt, cat, fg)
    if l.get('cupom_0020'):
        pv = r['preco_venda']
        pc = round(pv * 0.90, 2)
        out['cupom'][i] = dict(preco_venda=pv, preco_com_cupom=pc,
                               conta=calc.conta(pc, C, i, lt, cat, fg) if C else None, custo_st=r['custo_st'])
json.dump(out, open(S + 'refaz1212/extra_1212.json', 'w'), ensure_ascii=False, indent=1)
print('antes', len(out['antes']), 'cupom', len(out['cupom']))
