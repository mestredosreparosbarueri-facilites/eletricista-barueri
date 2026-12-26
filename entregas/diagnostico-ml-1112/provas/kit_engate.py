import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
b=requests.get(A+'/items/MLB5626052037',headers=H).json();cat=b['category_id'];lt=b['listing_type_id']
print('cat',cat,lt)
kits={'K2 engates':(17.98,'25x20x10',560),'Sifao univ + engate':(12.91,'30x20x10',600),'Sifao univ + 2 engates':(21.90,'30x20x12',880)}
out={}
for k,(c,dim,w) in kits.items():
    out[k]=[]
    for P in (29.99,34.99,39.99,44.99):
        f=requests.get(A+'/users/3345968017/shipping_options/free',headers=H,params={'dimensions':f'{dim},{w}','item_price':f'{P:.2f}','listing_type_id':lt,'mode':'me2','condition':'new','logistic_type':'xd_drop_off','verbose':'true'},timeout=30).json()['coverage']['all_country']['list_cost']
        fa=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={lt}&category_id={cat}',headers=H,timeout=30).json()['sale_fee_amount']
        m=P-c-0.04*P-fa-f-0.65;out[k].append((P,f,fa,round(m,2),round(m/P*100,1)))
    print(k,c,out[k])
json.dump(out,open('diag1112/kit_engate.json','w'),ensure_ascii=False)
