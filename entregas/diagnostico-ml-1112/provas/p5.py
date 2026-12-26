import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
c=json.load(open('diag1112/cat2.json'))
def m(o,P):
    fa=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={o["lt"]}&category_id={o["cat"]}',headers=H,timeout=30).json()['sale_fee_amount']
    mc=P-o['custo']-0.04*P-fa-o['frete']-0.65;return round(mc,2),round(mc/P*100,1),fa
neg=[i for i,o in c.items() if o.get('catalog') and o.get('pct_atual') is not None and o['pct_atual']<0 and i!='MLB7790693568']
out={}
for i in neg+['MLB7790693568','MLB5372144435']:
    o=c[i]
    if i in('MLB7790693568','MLB5372144435'): P=24.99
    else:
        lo,hi=o['custo'],o['custo']*4+40
        for _ in range(22):
            mid=(lo+hi)/2
            if m(o,mid)[1]>=5: hi=mid
            else: lo=mid
        import math; P=math.ceil(hi*10)/10-0.01
        if m(o,P)[1]<5: P+=0.1
        P=round(P,2)
    mc,p,fa=m(o,P)
    pr=requests.get(A+f'/seller-promotions/items/{i}?app_version=v2',headers=H,timeout=30)
    promos=[(x.get('type'),x.get('id'),x.get('status'),x.get('price')) for x in (pr.json() if pr.status_code==200 and isinstance(pr.json(),list) else [])]
    out[i]={'title':o['title'][:45],'hoje':o['efetivo'],'promo':o['promo'],'novo':P,'mc':mc,'pct':p,'fee':fa,'frete':o['frete'],'custo':o['custo'],'cstat':o['cstat'],'promos':promos}
    print(i,out[i])
json.dump(out,open('diag1112/p5_plano.json','w'),ensure_ascii=False,indent=1)
