# Só leitura: cruza cada resposta do lote com título + ficha técnica + variações (API do ML).
import sys,json,re
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S); import calc
L=[r for r in json.load(open(S+'/objecao_1312/lote/lote.json')) if r['status']=='gerado']
def pega(i):
    it=calc.G(f'/items/{i}?attributes=title,attributes,variations')
    vals=[it.get('title') or '']
    for a in it.get('attributes',[]) or []:
        if a.get('value_name'): vals.append(f"{a.get('id')}={a['value_name']}")
    for v in it.get('variations',[]) or []:
        for c in v.get('attribute_combinations',[]) or []:
            if c.get('value_name'): vals.append(f"VAR {c.get('id')}={c['value_name']}")
    return i,vals
with ThreadPoolExecutor(8) as ex: F=dict(ex.map(pega,[r['id'] for r in L]))
def norm(t): return t.lower().replace(',', '.')
NUM=re.compile(r'\d+(?:[.,]\d+)?')
CLAIM=re.compile(r'original|isolad|embalagem|etiqueta|certific|homolog|garant|norma|inmetro|anatel|fabricante|100 ?%|melhor|permanente|extern|intern|nr-?10|vde',re.I)
EVAS=re.compile(r'quantidade (do kit )?que voc[eê] escolher|^(confira|consulte|pergunte|fale)',re.I)
out=[]; tot=0; flag=0
for r in L:
    fonte=norm(' | '.join(F[r['id']]))
    nums_fonte=set(NUM.findall(fonte)); nums_fonte|={n.split('.')[0] for n in nums_fonte}
    for q,a,s in r['texto']:
        tot+=1; f=[]
        falt=[n for n in NUM.findall(norm(a)) if n not in nums_fonte and n.split('.')[0] not in nums_fonte and n.rstrip('0').rstrip('.') not in nums_fonte]
        if falt: f.append('número fora da ficha/título: '+', '.join(falt))
        if CLAIM.search(q+' '+a): f.append('alegação: '+', '.join(sorted({m.group(0).lower() for m in CLAIM.finditer(q+' '+a)})))
        if EVAS.search(a.strip()): f.append('resposta evasiva')
        if f: flag+=1
        out.append(dict(id=r['id'],titulo=F[r['id']][0],pergunta=q,resposta=a,repete_1012=(s!='novo'),alertas=f))
json.dump(dict(fichas=F,pares=out),open(S+'/objecao_1312/lote/confere.json','w'),ensure_ascii=False,indent=1)
print('pares',tot,'com alerta',flag,'sem alerta',tot-flag)
import collections
c=collections.Counter(x.split(':')[0] for p in out for x in p['alertas']); print(dict(c))
