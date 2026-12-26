import sys,os,requests,json,re;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';D='diag1112/'
it=json.load(open(D+'items.json')); cu=json.load(open(D+'custos.json'))
def g(u):
    for t in range(4):
        try:
            r=requests.get(A+u,headers=H,timeout=40)
            if r.status_code==429: import time; time.sleep(3); continue
            return r.status_code,(r.json() if r.text else {})
        except Exception: pass
    return 0,{}
FEE={}
def fee(P,lt,cat):
    k=(round(P,2),lt,cat)
    if k not in FEE:
        c,j=g(f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={lt}&category_id={cat}'); FEE[k]=j.get('sale_fee_amount') if isinstance(j,dict) else None
    return FEE[k]
def toks(s): return set(w for w in re.findall(r'[a-z0-9]+',s.lower()) if len(w)>1)
def work(i):
    x=it[i]; r={'id':i}
    c,j=g(f'/users/3345968017/shipping_options/free?item_id={i}&verbose=true')
    cov=(j.get('coverage') or {}).get('all_country') or {}
    r['frete_list']=cov.get('list_cost'); r['frete_desc']=(cov.get('discount') or {}).get('rate')
    c,p=g(f'/items/{i}/prices'); pr=p.get('prices',[]) if isinstance(p,dict) else []
    promo=[q['amount'] for q in pr if q.get('type')=='promotion']; r['preco_efetivo']=min(promo) if promo else x['price']; r['em_promocao']=bool(promo)
    # variacoes
    if x['nvar']:
        c,b=g(f'/items/{i}'); vs=[]
        for v in b.get('variations',[]):
            sku=next((a.get('value_name') for a in v.get('attributes',[]) if a['id']=='SELLER_SKU'),None)
            vs.append({'var_id':v['id'],'sku':sku,'price':v.get('price'),'stock':v.get('available_quantity'),'nome':' / '.join(a.get('value_name') or '' for a in v.get('attribute_combinations',[]))})
        r['variacoes']=vs
    # catalogo: paginas parecidas
    if x['catalog'] and x.get('cpid'):
        c,pp=g(f"/products/{x['cpid']}"); nm=pp.get('name',''); dom=pp.get('domain_id'); r['produto_nome']=nm
        c,s=g('/products/search?status=active&site_id=MLB&limit=50&q='+requests.utils.quote(nm))
        t0=toks(nm); sim=[q['id'] for q in s.get('results',[]) if q.get('domain_id')==dom and t0 and len(t0&toks(q.get('name','')))/len(t0)>=0.7]
        r['paginas_parecidas']=len(sim); r['paginas_ids']=sim[:15]
    return r
with ThreadPoolExecutor(8) as ex: res={r['id']:r for r in ex.map(work,list(it))}
# margem por anuncio no preco efetivo (fee API + frete list_cost)
for i,r in res.items():
    x=it[i]; c=cu[i]['custo']; P=r['preco_efetivo']; f=r['frete_list']
    fa=fee(P,x['lt'],x['cat'])
    if c is not None and fa is not None and f is not None:
        mc=P-c-0.04*P-fa-f-0.65; r['mc']=round(mc,2); r['pct']=round(mc/P*100,1)
    else: r['mc']=r['pct']=None
    r['fee']=fa
    if x['catalog'] and x.get('ptw') and c is not None and f is not None:
        fp=fee(x['ptw'],x['lt'],x['cat'])
        if fp is not None: r['pct_ptw']=round((x['ptw']-c-0.04*x['ptw']-fp-f-0.65)/x['ptw']*100,1)
    for v in r.get('variacoes',[]):
        vc=None
        # custo por variacao: reaproveita custos.json via sku de outro anuncio com mesmo sku
        for j2,c2 in cu.items():
            if c2['sku']==v['sku'] and c2['custo'] is not None: vc=c2['custo']; break
        v['custo']=vc
        if vc is not None and v['price'] and f is not None:
            fv=fee(v['price'],x['lt'],x['cat'])
            if fv is not None: v['pct']=round((v['price']-vc-0.04*v['price']-fv-f-0.65)/v['price']*100,1)
json.dump(res,open(D+'completa.json','w'),ensure_ascii=False)
from collections import Counter
print('itens',len(res),'com frete',sum(1 for r in res.values() if r['frete_list'] is not None),'em promocao',sum(1 for r in res.values() if r['em_promocao']),'com margem',sum(1 for r in res.values() if r['pct'] is not None))
print('variacoes', sum(len(r.get('variacoes',[])) for r in res.values()))
