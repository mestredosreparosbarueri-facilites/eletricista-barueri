import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
def pkg(i):
    b=requests.get(A+f'/items/{i}',headers=H).json();a={x['id']:x.get('value_name') for x in b['attributes']}
    f=lambda k:float((a.get(k) or '0').split()[0].replace(',','.'))
    return {'h':f('SELLER_PACKAGE_HEIGHT'),'w':f('SELLER_PACKAGE_WIDTH'),'l':f('SELLER_PACKAGE_LENGTH'),'g':f('SELLER_PACKAGE_WEIGHT'),'cat':b['category_id'],'lt':b['listing_type_id']}
C={'engate':('MLB5626052037',8.99,'CONF NF 1042462 28/08'),'luconi':('MLB7985509164',11.20,'CONF NF 1072761 09/12'),'krona':('MLB5551685541',4.95,'CONF NF 1061986 04/11'),
   'universal':('MLB7790687594',3.92,'PROV FluxoPro, sem NF'),'chave8x1':('MLB8069907988',16.90,'CONF NF 1067141 19/11')}
P={k:pkg(v[0]) for k,v in C.items()}
for k,v in P.items(): print(k,v)
VEDA=(2.10,'PROV FluxoPro Veda Rosca Hydro 10m, sem NF',50)
cat_h1=requests.get(A+'/items/MLB5688149061',headers=H).json()['category_id']
kits={'K1 engate+Luconi+chave8x1+veda':{'engate':1,'luconi':1,'chave8x1':1},
      'K2 engate+sifao Krona+veda':{'engate':1,'krona':1},
      'K3a 2 engates':{'engate':2},'K3b 3 engates':{'engate':3},'K3c 5 engates':{'engate':5},
      'K4 sifao universal+2 engates+veda':{'universal':1,'engate':2}}
veda={'K1 engate+Luconi+chave8x1+veda','K2 engate+sifao Krona+veda','K4 sifao universal+2 engates+veda'}
res={}
for k,comp in kits.items():
    custo=sum(C[c][1]*n for c,n in comp.items())+(VEDA[0] if k in veda else 0)
    g=sum(P[c]['g']*n for c,n in comp.items())+(VEDA[2] if k in veda else 0)
    L=max(P[c]['h'] for c in comp);W=max(P[c]['w'] for c in comp);Hh=sum(P[c]['l']*n for c,n in comp.items())+ (1 if k in veda else 0)
    dim=f'{int(L)}x{int(W)}x{int(Hh)}'
    cat=cat_h1 if ('veda' in k) else P['engate']['cat']; lt='gold_special'
    def mc(Pr):
        f=requests.get(A+'/users/3345968017/shipping_options/free',headers=H,params={'dimensions':f'{dim},{int(g)}','item_price':f'{Pr:.2f}','listing_type_id':lt,'mode':'me2','condition':'new','logistic_type':'xd_drop_off','verbose':'true'},timeout=30).json()['coverage']['all_country']['list_cost']
        fa=requests.get(A+f'/sites/MLB/listing_prices?price={Pr:.2f}&listing_type_id={lt}&category_id={cat}',headers=H,timeout=30).json()['sale_fee_amount']
        m=Pr-custo-0.04*Pr-fa-f-0.65;return round(m,2),round(m/Pr*100,1),fa,f
    def alvo(p):
        Pr=custo
        while mc(Pr)[1]<p: Pr+=1
        Pr=Pr-0.01
        while mc(Pr)[1]<p: Pr+=0.5
        return round(Pr,2),mc(Pr)
    res[k]={'custo':round(custo,2),'peso_g':g,'pacote':dim,'cat':cat,'p0':alvo(0),'p8':alvo(8),'p15':alvo(15),'p20':alvo(20)}
    print(k,res[k],flush=True)
json.dump(res,open('diag1112/kits_hidra.json','w'),ensure_ascii=False,indent=1)
