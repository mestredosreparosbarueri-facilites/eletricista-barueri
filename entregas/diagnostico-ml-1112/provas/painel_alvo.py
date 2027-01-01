import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
it=json.load(open('diag1112/items.json'));out={}
for i,c,f in [('MLB7790693568',10.3,6.95),('MLB7859928622',10.4,6.85)]:
    for P in [x/2 for x in range(40,70)]:
        fa=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={it[i]["lt"]}&category_id={it[i]["cat"]}',headers=H,timeout=20).json()['sale_fee_amount']
        m=P-c-0.04*P-fa-f-0.65;p=m/P*100
        out.setdefault(i,{})
        if p>=10 and 'p10' not in out[i]: out[i]['p10']=(P,round(m,2),round(p,1),fa)
        if p>=20 and 'p20' not in out[i]: out[i]['p20']=(P,round(m,2),round(p,1),fa);break
json.dump(out,open('diag1112/precos_alvo.json','w'),indent=1);print(out)
