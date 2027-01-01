import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';D='diag1112/'
it=json.load(open(D+'items.json')); fp=json.load(open(D+'fp_stock.json'))
cpa=json.load(open('custo_por_anuncio.json')); v3={x['id']:x for x in json.load(open('preco/tabela_formula_v3.json'))}; cps=json.load(open('custo_por_sku.json'))
fps={x['sku'].strip():x for x in fp if x.get('sku')}
skus=sorted({x['sku'] for x in it.values() if x['sku']}|{s for x in it.values() for s in x['varskus'] if s})
def fis(s):
    r=requests.get(A+f'/items/fiscal_information/{requests.utils.quote(s,safe="")}',headers=H,timeout=30)
    return s,(r.json().get('cost') if r.status_code==200 else None)
with ThreadPoolExecutor(8) as ex: fc=dict(ex.map(fis,skus))
out={}
for i,x in it.items():
    s=x['sku']; c=None
    if i in v3 and v3[i].get('custo_nf'):
        f=v3[i]['fonte_custo'] or ''; c=(v3[i]['custo_nf'],'CONFIRMADO' if (f.startswith('NF') or f.startswith('Paulo')) else 'PROVISÓRIO','tabela v3 (kit total): '+f)
    elif i in cpa: c=(cpa[i][0],'CONFIRMADO',cpa[i][2])
    elif s in cps: c=(cps[s][0],'CONFIRMADO',cps[s][1])
    elif s in fps and fps[s].get('cost_price'): c=(fps[s]['cost_price'],'PROVISÓRIO','FluxoPro '+(fps[s].get('updated_date') or '')[:10])
    elif fc.get(s): c=(fc[s],'PROVISÓRIO','ML dados fiscais (custo informado)')
    out[i]={'sku':s,'custo':c[0] if c else None,'status':c[1] if c else 'AUSENTE','fonte':c[2] if c else None}
TK={'MDR032':10,'MDR034':3,'MDR038':5}
for i,v in out.items():
    if v['sku'] in TK: v.update(custo=round(7.03*TK[v['sku']],2),status='CONFIRMADO',fonte='Paulo 11/12: Tekbond 7,03/un x %d'%TK[v['sku']])
json.dump(out,open(D+'custos.json','w'),ensure_ascii=False,indent=0)
from collections import Counter; print(Counter(v['status'] for v in out.values()))
