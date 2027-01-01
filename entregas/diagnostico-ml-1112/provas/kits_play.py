import sys,os,requests,json,collections;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
t=json.load(open('shopee_live/blumenau_tabela_v3.json'));it=json.load(open('diag1112/items.json'));r=json.load(open('diag1112/completa.json'))
out=[]
for k in t:
    i=k['ml']
    if i not in it: out.append({'sku':k['sku'],'id':i,'status':'nao ativo'});continue
    x=it[i];P=r[i]['preco_efetivo'];f=r[i]['frete_list'];c=round(k['n']*k['custo_un'],2)
    fee=requests.get(A+f'/sites/MLB/listing_prices?price={P:.2f}&listing_type_id={x["lt"]}&category_id={x["cat"]}',headers=H).json().get('sale_fee_amount')
    mc=P-c-0.04*P-fee-f-0.65
    out.append({'sku':k['sku'],'id':i,'n':k['n'],'custo_un':k['custo_un'],'custo_kit':c,'preco':P,'fee':fee,'frete':f,'mc':round(mc,2),'pct':round(mc/P*100,1),'visitas30':x['visits30'],'vendidos':x['sold'],'cstat':'PROVISÓRIO (tabela blumenau v3; FP diz custo = suposição)'})
json.dump(out,open('diag1112/kits_play.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter('VERMELHO' if o['pct']<10 else 'LARANJA' if o['pct']<15 else 'AMARELO' if o['pct']<20 else 'VERDE' for o in out if 'pct' in o)
print(c, 'visitas30 total',sum(o.get('visitas30',0) for o in out),'vendidos',sum(o.get('vendidos',0) for o in out))
for o in out[:40]: print(o.get('sku'),o.get('preco'),o.get('custo_kit'),o.get('frete'),o.get('pct'),o.get('visitas30'),o.get('status',''))
