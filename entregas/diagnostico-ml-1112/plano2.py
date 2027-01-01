import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com';D='diag1112/'
it=json.load(open(D+'items.json')); cu=json.load(open(D+'custos.json')); od=json.load(open(D+'orders60.json')); cm={r['id']:r for r in json.load(open(D+'catalogo_ptw.json'))}
def fee(P,lt,cat):
    r=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={lt}&category_id={cat}',headers=H,timeout=30).json(); return r.get('sale_fee_amount'),(r.get('sale_fee_details') or {})
out=[]
for i in ['MLB7790693568','MLB5551044139','MLB7859928622','MLB7797123272','MLB7796737748','MLB7984386916']:
    x=it[i]; c=cu[i]['custo']
    single=[o['ship_cost'] for o in od if o['status']!='cancelled' and len(o['items'])==1 and o['items'][0]['id']==i and o['items'][0]['qty']==1 and not o['pack'] and o['ship_cost'] is not None]
    f=round(sum(single)/len(single),2) if single else None
    _,d=fee(30.0,x['lt'],x['cat']); pct=d.get('percentage_fee',12)/100; ff=d.get('fixed_fee',0)
    def solve(m): return round((c+f+0.65+ff)/(1-0.04-pct-m),2) if f is not None else None
    P10,P20=solve(0.10),solve(0.20)
    chk={}
    for nm,P in (('p10',P10),('p20',P20)):
        if P: fa,_=fee(P,x['lt'],x['cat']); chk[nm]=round((P-c-0.04*P-fa-f-0.65)/P*100,1)
    fa,_=fee(x['price'],x['lt'],x['cat']); cur=None if f is None else round((x['price']-c-0.04*x['price']-fa-f-0.65)/x['price']*100,1)
    r={'id':i,'t':x['title'][:34],'preco':x['price'],'custo':c,'cstat':cu[i]['status'],'frete_unit_pedidos_simples':f,'n_simples':len(single),'pct_atual':cur,'ptw':cm.get(i,{}).get('ptw'),'p10':P10,'p20':P20,'conferido_api':chk,'comissao%':pct*100,'tarifa_fixa':ff}
    out.append(r); print(r)
json.dump(out,open(D+'plano_precos.json','w'),ensure_ascii=False,indent=0)
