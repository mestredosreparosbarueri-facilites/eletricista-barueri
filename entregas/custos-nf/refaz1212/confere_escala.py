# Conferência independente (só leitura) dos preços gravados pelo aplica_escala.py + disputa de catálogo
import json, sys, requests
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/'
E='/home/user/eletricista-barueri/entregas/custos-nf/'
sys.path.insert(0,S); import mltok
A='https://api.mercadolibre.com'; H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']}
log=json.load(open(E+'log_precos_escala_1212.json'))
R={l['id']:l for l in json.load(open(S+'refaz1212/escala_rel_1212.json'))}
def um(reg):
    i=reg['id']
    it=requests.get(f'{A}/items/{i}?attributes=id,price,status,shipping,catalog_listing',headers=H,timeout=30).json()
    o=dict(id=i,sku=reg['sku'],grupo=reg['grupo'],novo=reg.get('novo'),agora=it.get('price'),status=it.get('status'),
           fg=(it.get('shipping') or {}).get('free_shipping'),catalogo=it.get('catalog_listing'))
    if it.get('catalog_listing'):
        p=requests.get(f'{A}/items/{i}/price_to_win?siteId=MLB&version=v2',headers=H,timeout=30).json()
        o.update(disputa=p.get('status'),ptw=p.get('price_to_win'),motivo=p.get('reason'),
                 vencedor=(p.get('winner') or {}).get('price'),vencedor_id=(p.get('winner') or {}).get('item_id'))
    return o
with ThreadPoolExecutor(6) as ex: out=list(ex.map(um,log))
json.dump(out,open(S+'refaz1212/confere_escala_1212.json','w'),ensure_ascii=False,indent=1)
okp=[o for o in out if o['novo'] is not None and o['agora'] is not None and abs(o['agora']-o['novo'])<0.011]
print('itens',len(out),'preço igual ao gravado',len(okp))
dif=[o for o in out if o not in okp]
for o in dif: print('DIFERENTE',o['id'],o['sku'],o['novo'],o['agora'],o['status'])
cat=[o for o in out if o.get('catalogo')]
from collections import Counter
print('catálogo',len(cat),Counter(o.get('disputa') for o in cat))
for o in cat: print(o['id'],o['sku'],o['grupo'][:28],'novo',o['novo'],'agora',o['agora'],o.get('disputa'),'ptw',o.get('ptw'),'venc',o.get('vencedor'),o.get('motivo'),'fg',o['fg'])
sk=R.get('MLB5372144435'); print('pulado na conta:',{k:sk.get(k) for k in ('preco_hoje','preco_proposto','grupo','titulo') if sk})
