import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
it=json.load(open('diag1112/items.json'))['MLB7796737748'];c=6*6.20;out={}
for P in (60,65,70,75,80):
    j=requests.get(A+'/users/3345968017/shipping_options/free',headers=H,timeout=20,params={'dimensions':'18x9x12,1962','item_price':f'{P:.2f}','listing_type_id':it['lt'],'mode':'me2','condition':'new','logistic_type':'xd_drop_off','verbose':'true'}).json()
    f=j['coverage']['all_country']['list_cost']
    fa=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={it["lt"]}&category_id={it["cat"]}',headers=H,timeout=20).json()['sale_fee_amount']
    m=P-c-0.04*P-fa-f-0.65;out[P]={'frete':f,'fee':fa,'mc':round(m,2),'pct':round(m/P*100,1)};print(P,out[P],flush=True)
b=json.load(open('diag1112/bundle.json'));b['K2']={'custo':c,'pacote':'18x9x12 cm, 1962 g (6 x 327 g do cadastro; caixa = suposição)','separado_6un':121.5,'precos':out}
json.dump(b,open('diag1112/bundle.json','w'),ensure_ascii=False,indent=1)
