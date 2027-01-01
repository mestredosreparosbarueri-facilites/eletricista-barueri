# Só leitura: dados frescos dos itens da entrevista/aplicação
import json, sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
sys.path.insert(0,S+'refaz1212'); sys.path.insert(0,S)
import calc
NAT='P-MLB18407186'
R={l['id']:l for l in json.load(open(S+'refaz1212/escala_rel_1212.json'))}
G={'APROVADO_PERDA':['MLB5556462627','MLB5549935975','MLB5679175519'],'APROVADO_MDR035':['MLB5551044139'],
   'B_RESTO':['MLB8027075766','MLB5551044635','MLB5588839477','MLB7790840900','MLB8042085946','MLB8129320742','MLB7790791300',
              'MLB8135363614','MLB8139055478','MLB5612059965','MLB5438244247','MLB8027075780'],
   'SEM_CONVITE':['MLB5551685541','MLB7985509070','MLB5378326649','MLB8042086116'],'DEAL_1212':['MLB8069935732','MLB5626022551']}
def um(a):
    g,i=a; l=R[i]; C=l['custo']
    it=calc.G(f'/items/{i}?attributes=id,price,status,available_quantity,listing_type_id,category_id,shipping')
    pr=calc.G(f'/seller-promotions/items/{i}?app_version=v2'); pr=pr if isinstance(pr,list) else []
    fg=bool((it.get('shipping') or {}).get('free_shipping')); lt,cat,p=it['listing_type_id'],it['category_id'],it['price']
    nat=next((x for x in pr if x.get('id')==NAT),None); pd=next((x for x in pr if x.get('type')=='PRICE_DISCOUNT'),None)
    ini=[(x.get('type'),x.get('name'),x.get('price'),x.get('finish_date')) for x in pr if x.get('status')=='started']
    o=dict(g=g,id=i,sku=l['sku'],preco=p,status=it.get('status'),est=it.get('available_quantity'),custo=C,p0=l.get('p0'),vend=l['vendas30'],vis=l['visitas30'],ativa=ini,
           nat=nat and (nat.get('status'),nat.get('min_discounted_price'),nat.get('max_discounted_price')),
           pd=pd and (pd.get('status'),pd.get('min_discounted_price'),pd.get('max_discounted_price')))
    if C:
        o['lucro_agora']=calc.conta(p,C,i,lt,cat,fg)['lucro']
        if nat and nat.get('max_discounted_price'):
            c=calc.conta(nat['max_discounted_price'],C,i,lt,cat,fg); o['lucro_nat_max']=c['lucro']; o['marg_nat_max']=c['margem_merc']
        if l.get('p0'):
            for pp in (l['p0'],12.51,12.99):
                if pp>=l['p0']-1e-9:
                    c=calc.conta(pp,C,i,lt,cat,fg); o[f'lucro_{pp}']=c['lucro']
    return o
lst=[(g,i) for g,v in G.items() for i in v]
with ThreadPoolExecutor(4) as ex: out=list(ex.map(um,lst))
json.dump(out,open(S+'refaz1212/fresco_1212.json','w'),ensure_ascii=False,indent=1)
for o in out: print(json.dumps(o,ensure_ascii=False))
