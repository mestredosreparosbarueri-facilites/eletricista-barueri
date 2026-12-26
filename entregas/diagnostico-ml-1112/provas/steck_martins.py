import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
M={'4203907':(11.49,'1P 40A CEMIG','5832529 24/11'),'4203875':(5.89,'1P 10A','5832529 24/11'),'4203885':(19.91,'2P 16A','5832529 24/11'),'4203888':(19.91,'2P 32A','5832529 24/11'),
'4203889':(19.47,'2P 40A','5832529 24/11'),'4203890':(19.47,'2P 50A','5832529 24/11'),'4203891':(19.90,'2P 63A','5832529 24/11'),'4203883':(23.28,'2P 6A','5832529 24/11'),
'4203876':(6.99,'1P 16A','3055276 25/11'),'4203877':(6.99,'1P 20A','3055276 25/11'),'4203878':(6.99,'1P 25A','3055276 25/11'),'4203879':(6.99,'1P 32A','3055276 25/11'),
'4203880':(8.31,'1P 40A','3055276 25/11'),'4203884':(24.06,'2P 10A','3055276 25/11'),'4203899':(34.74,'3P 50A','3055276 25/11'),'4203900':(44.46,'3P 63A','3055276 25/11')}
json.dump(M,open('diag1112/martins_nf.json','w'),ensure_ascii=False)
c=json.load(open('diag1112/cat2.json'));it=json.load(open('diag1112/items.json'))
for i,x in it.items():
    sku=(x.get('sku') or '');code=sku.replace('MRT-','')
    if code in M:
        b=requests.get(A+f'/items/{i}',headers=H).json();P=b['price'];st=b['status']
        pr=requests.get(A+f'/items/{i}/prices',headers=H).json().get('prices',[]);promo=[q['amount'] for q in pr if q.get('type')=='promotion'];ef=min(promo) if promo else P
        cu=M[code][0];o=c[i]
        fa=requests.get(A+f'/sites/MLB/listing_prices?price={ef:.2f}&listing_type_id={o["lt"]}&category_id={o["cat"]}',headers=H).json()['sale_fee_amount']
        m=ef-cu-0.04*ef-fa-o['frete']-0.65
        print(i,sku,M[code][1],st,'preco',ef,'custo Martins',cu,'(eu usava',o['custo'],')','margem',round(m/ef*100,1),'%','cat' if o.get('catalog') else 'prop')
