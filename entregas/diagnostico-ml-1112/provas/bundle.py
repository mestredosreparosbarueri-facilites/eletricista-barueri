import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
def fee(P,lt,cat): return requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={lt}&category_id={cat}',headers=H).json()['sale_fee_amount']
def frete(dim,peso,P,lt):
    j=requests.get(A+'/users/3345968017/shipping_options/free',headers=H,params={'dimensions':f'{dim},{peso}','item_price':f'{P:.2f}','listing_type_id':lt,'mode':'me2','condition':'new','logistic_type':'xd_drop_off','verbose':'true'}).json()
    return j['coverage']['all_country']['list_cost']
def mc(P,c,lt,cat,f): fa=fee(P,lt,cat); m=P-c-0.04*P-fa-f-0.65; return round(m,2),round(m/P*100,1),fa
def alvo(c,lt,cat,f,pct):
    P=c
    while True:
        m,p,fa=mc(P,c,lt,cat,f)
        if p>=pct: return round(P,2),m,p,fa
        P+=0.5
b=requests.get(A+'/items/MLB7796737748',headers=H).json()
print('spot pkg',[(a['id'],a.get('value_name')) for a in b['attributes'] if 'PACKAGE' in a['id']])
res={}
# K1 painel 12W 6500K x10 (anuncio existente MLB5644165119, PLAY12S65-K10)
c1=10*10.30; f1=21.65; lt='gold_special'
x=requests.get(A+'/items/MLB5644165119',headers=H).json(); cat1=x['category_id']; lt1=x['listing_type_id']
res['K1']={'atual':(149.99,)+mc(149.99,c1,lt1,cat1,f1),'p10':alvo(c1,lt1,cat1,f1,10),'p20':alvo(c1,lt1,cat1,f1,20),'cat':cat1,'lt':lt1,'custo':c1,'frete':f1,
  'separado_10un':round(10*29.76,2)}
# K2 spot 6W redondo x6 (novo) custo 6.20 confirmado; pacote estimado
c2=6*6.20; it=json.load(open('diag1112/items.json'))['MLB7796737748']
f2=frete('20x15x15',6*120,60,it['lt'])
res['K2']={'frete':f2,'p10':alvo(c2,it['lt'],it['cat'],f2,10),'p20':alvo(c2,it['lt'],it['cat'],f2,20),'custo':c2,'separado_6un':round(6*20.25,2)}
json.dump(res,open('diag1112/bundle.json','w'),ensure_ascii=False,indent=1);print(json.dumps(res,ensure_ascii=False))
