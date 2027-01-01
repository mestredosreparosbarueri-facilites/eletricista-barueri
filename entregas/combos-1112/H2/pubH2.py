import sys,os,json,requests;S=os.getcwd();sys.path.insert(1,S)
import mltok
from mltok import get
try: t,u=mltok.tok()
except Exception as e: print('refresh falhou, uso token salvo',e); t=mltok.env['ML_TOKEN']
H={'Authorization':'Bearer '+t}
ref=get('/items/MLB7790650398',t)['attributes']
keep=[a for a in ref if a['id'] not in('SELLER_SKU','GTIN','BRAND','MODEL','LINE','EMPTY_GTIN_REASON','ITEM_CONDITION','PACKAGE_LENGTH','PACKAGE_WIDTH','PACKAGE_HEIGHT','PACKAGE_WEIGHT','SALE_FORMAT','UNITS_PER_PACK','SELLER_PACKAGE_HEIGHT','SELLER_PACKAGE_LENGTH','SELLER_PACKAGE_WIDTH','SELLER_PACKAGE_WEIGHT','PACKAGE_DATA_SOURCE','ITEM_CONDITION') and a.get('value_name')]
at=[{'id':a['id'],'value_name':a['value_name']} for a in keep]
at+=[{'id':'BRAND','value_name':'Flex Brasil'},{'id':'MODEL','value_name':'Kit H2 Sifão Sanfonado Universal + veda rosca + chave 8 em 1'},{'id':'EMPTY_GTIN_REASON','value_id':'17055159'},{'id':'SELLER_SKU','value_name':'KIT-H2-1112'},
 {'id':'SELLER_PACKAGE_HEIGHT','value_name':'10 cm'},{'id':'SELLER_PACKAGE_LENGTH','value_name':'32 cm'},{'id':'SELLER_PACKAGE_WIDTH','value_name':'14 cm'},{'id':'SELLER_PACKAGE_WEIGHT','value_name':'600 g'}]
print([(a['id'],a.get('value_name')) for a in at],flush=True)
def up(f):
    j=requests.post('https://api.mercadolibre.com/pictures/items/upload',headers=H,files={'file':open(f,'rb')},timeout=60).json(); return {'id':j['id']}
T='Kit Sifão Sanfonado Universal Veda Rosca E Chave Lavatório'
body={'family_name':T,'category_id':'MLB277472','price':64.99,'currency_id':'BRL','available_quantity':5,'buying_mode':'buy_it_now','condition':'new','listing_type_id':'gold_special',
 'sale_terms':[{'id':'WARRANTY_TYPE','value_id':'2230279'},{'id':'WARRANTY_TIME','value_name':'90 dias'}],
 'shipping':{'mode':'me2','local_pick_up':False,'free_shipping':True},'attributes':at}
body['pictures']=[up(f'k1112b/h1/H2_{i}.jpg') for i in range(1,7)]
v=requests.post('https://api.mercadolibre.com/items/validate',headers=H,json=body,timeout=60); print('validate',v.status_code,v.text[:900],flush=True)
errs=[c for c in (v.json().get('cause',[]) if v.text else []) if c.get('type')=='error']
if errs: sys.exit('erro')
r=requests.post('https://api.mercadolibre.com/items',headers=H,json=body,timeout=90); j=r.json(); print('post',r.status_code,j.get('id'),j.get('status'),j.get('title'),flush=True)
if j.get('id'):
    json.dump({'kit':'H2','id':j['id'],'preco':64.99,'permalink':j.get('permalink')},open('k1112b/log_pub_H2.json','w'))
    d=requests.post(f"https://api.mercadolibre.com/items/{j['id']}/description",headers=H,json={'plain_text':open('/home/user/eletricista-barueri/entregas/combos-1112/H2/desc_final.txt').read()},timeout=60); print('desc',d.status_code,d.text[:200])
