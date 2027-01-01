# Só leitura: todos os anúncios ativos, quantidade vendida por anúncio (ficha e título) e foto de capa.
import sys, json, re, os, requests
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
U=3345968017; OUT=S+'/capa_qtd_1312'
ids=[]; off=0
while True:
    r=calc.G(f'/users/{U}/items/search?status=active&limit=100&offset={off}')
    ids+=r.get('results',[]); off+=100
    if off>=r.get('paging',{}).get('total',0): break
print('ativos',len(ids))
QT=[re.compile(p,re.I) for p in [
 r'\b(\d{1,4})\s*(unidades|unidade|unid\.?|und\.?|un\.?|pçs|pcs|peças|pecas|pç|pares|rolos|cartelas|pacotes)\b',
 r'\bkit\s*(?:com\s*|c/\s*)?(\d{1,4})\b', r'\bc/\s*(\d{1,4})\b', r'\bcom\s+(\d{1,4})\b(?!\s*(mm|cm|m|v|w|a|g|kg|ml|l)\b)',
 r'\b(?:pacote|cartela|caixa|jogo|conjunto)\s*(?:com\s*|c/\s*)?(\d{1,4})\b(?!\s*(mm|cm|m|v|w|a|g|kg|ml|l|x)\b)']]
dados={}
for n,i in enumerate(ids):
    it=calc.G(f'/items/{i}')
    at={a['id']:a.get('value_name') for a in it.get('attributes') or []}
    t=it.get('title','')
    tq=None
    for rx in QT:
        m=rx.search(t)
        if m:
            g=[x for x in m.groups() if x and x.isdigit()]
            if g: tq=int(g[0]); break
    if re.search(r'\bpar\b',t,re.I) and not tq: tq=2
    up=at.get('UNITS_PER_PACK'); 
    try: up=int(float(str(up).split()[0])) if up else None
    except: up=None
    pics=[dict(id=p['id'],url=p.get('secure_url') or p.get('url')) for p in it.get('pictures') or []]
    dados[i]=dict(titulo=t,cat=bool(it.get('catalog_listing')),preco=it.get('price'),up_id=it.get('user_product_id'),
      sku=at.get('SELLER_SKU'),units_per_pack=up,sale_format=at.get('SALE_FORMAT'),qtd_titulo=tq,
      fotos=pics,variacoes=len(it.get('variations') or []),estoque=it.get('available_quantity'),vendidos=it.get('sold_quantity'),
      categoria=it.get('category_id'))
json.dump(dados,open(OUT+'/escopo.json','w'),ensure_ascii=False,indent=1)
multi={k:v for k,v in dados.items() if (v['units_per_pack'] or 1)>1 or (v['qtd_titulo'] or 1)>1 or (v['sale_format'] or '').lower()=='pack'}
prop={k:v for k,v in multi.items() if not v['cat']}
print('multi-unidade:',len(multi),'| próprios:',len(prop),'| catálogo:',len(multi)-len(prop))
div=[(k,v['units_per_pack'],v['qtd_titulo']) for k,v in multi.items() if v['units_per_pack'] and v['qtd_titulo'] and v['units_per_pack']!=v['qtd_titulo']]
print('ficha x título divergentes:',div)
# baixa as capas dos próprios multi-unidade
for k,v in prop.items():
    f=f'{OUT}/thumbs/{k}.jpg'
    if os.path.exists(f) or not v['fotos']: continue
    r=requests.get(v['fotos'][0]['url'],timeout=30)
    open(f,'wb').write(r.content)
print('capas baixadas')
