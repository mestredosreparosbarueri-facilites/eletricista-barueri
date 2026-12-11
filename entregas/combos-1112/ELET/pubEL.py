import sys,os,json,requests;sys.path.insert(1,os.getcwd())
import mltok
t=mltok.env['ML_TOKEN'];H={'Authorization':'Bearer '+t}
E='/home/user/eletricista-barueri/entregas/combos-1112/ELET'
TIT=json.load(open(E+'/titulos.json'));PR=json.load(open('k1112b/eletr_precos.json'))
PK={1:('8','15','12','250'),3:('10','20','15','500'),5:('10','25','20','800'),10:('15','30','25','1500')}
DRY='--dry' in sys.argv; ONLY=[a for a in sys.argv[1:] if not a.startswith('--')]
log=json.load(open('k1112b/log_pub_EL.json')) if os.path.exists('k1112b/log_pub_EL.json') else {}
def up(f):
    j=requests.post('https://api.mercadolibre.com/pictures/items/upload',headers=H,files={'file':open(f,'rb')},timeout=60).json(); return {'id':j['id']}
for k in ONLY or TIT:
    if k in log: print(k,'já publicado',log[k]['id']); continue
    n=int(k[1:]); h,l,w,g=PK[n]; d=k[0]=='D'
    at=[{'id':'BRAND','value_name':'Genérica'},{'id':'LINE','value_name':'Ouro'},{'id':'COLOR','value_name':'Branco'},{'id':'MATERIAL','value_name':'Antichama'},
        {'id':'MODEL','value_name':f'Kit {k} Radial Ouro + caixinha 4x2'},{'id':'EMPTY_GTIN_REASON','value_id':'17055159','value_name':'O produto é um kit ou pack'},{'id':'SELLER_SKU','value_name':f'KIT-{k}-1112'},
        {'id':'BUTTONS_NUMBER','value_name':'2' if d else '1'},
        {'id':'WITH_ELECTRICAL_OUTLET','value_name':'Sim'},{'id':'WITH_WI_FI','value_name':'Não'},
        {'id':'SELLER_PACKAGE_HEIGHT','value_name':h+' cm'},{'id':'SELLER_PACKAGE_LENGTH','value_name':l+' cm'},{'id':'SELLER_PACKAGE_WIDTH','value_name':w+' cm'},{'id':'SELLER_PACKAGE_WEIGHT','value_name':g+' g'}]
    p=round(PR[k]['preco'],2)
    body={'family_name':TIT[k],'category_id':'MLB269929','price':p,'currency_id':'BRL','available_quantity':5,'buying_mode':'buy_it_now','condition':'new','listing_type_id':'gold_special',
     'sale_terms':[{'id':'WARRANTY_TYPE','value_id':'2230279'},{'id':'WARRANTY_TIME','value_name':'90 dias'}],
     'shipping':{'mode':'me2','local_pick_up':False,'free_shipping':True},'attributes':at}
    body['pictures']=[up(f'k1112b/el/{k}_{i}.jpg') for i in range(1,6)]
    v=requests.post('https://api.mercadolibre.com/items/validate',headers=H,json=body,timeout=60)
    errs=[c for c in (v.json().get('cause',[]) if v.text else []) if c.get('type')=='error']
    print(k,'validate',v.status_code,[c.get('code') for c in (v.json().get('cause',[]) if v.text else [])],flush=True)
    if errs: print(errs); continue
    if DRY: continue
    r=requests.post('https://api.mercadolibre.com/items',headers=H,json=body,timeout=90); j=r.json(); print(k,'post',r.status_code,j.get('id'),j.get('status'),j.get('title'),flush=True)
    if j.get('id'):
        ds=requests.post(f"https://api.mercadolibre.com/items/{j['id']}/description",headers=H,json={'plain_text':open(f'{E}/desc_{k}.txt').read()},timeout=60)
        log[k]={'id':j['id'],'preco':p,'title':j.get('title'),'permalink':j.get('permalink'),'desc':ds.status_code}
        json.dump(log,open('k1112b/log_pub_EL.json','w'),ensure_ascii=False,indent=1); print(k,'desc',ds.status_code)
    else: print(j)
