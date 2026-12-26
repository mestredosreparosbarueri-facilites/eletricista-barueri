import sys,os,requests,json,time,datetime;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN'],'Content-Type':'application/json'};A='https://api.mercadolibre.com'
p5=json.load(open('diag1112/p5_plano.json'))
precos={i:v['novo'] for i,v in p5.items()}
precos.update({'MLB7984386916':43.00,'MLB8129320620':25.17})
sair_promo=['MLB7790693568','MLB5372144435','MLB7859928622','MLB7984386916']
log=[]
def L(**k): k['ts']=datetime.datetime.utcnow().isoformat();log.append(k);print(k,flush=True)
for i in sair_promo:
    r=requests.delete(A+f'/seller-promotions/items/{i}?promotion_type=DEAL&promotion_id=P-MLB18377236&app_version=v2',headers=H)
    L(acao='sair_promo',id=i,status=r.status_code,resp=r.text[:200])
time.sleep(3)
for i,P in precos.items():
    antes=requests.get(A+f'/items/{i}',headers=H).json().get('price')
    r=requests.put(A+f'/items/{i}',headers=H,json={'price':P})
    L(acao='preco',id=i,antes=antes,novo=P,status=r.status_code,resp=r.text[:200] if r.status_code!=200 else '')
r=requests.put(A+'/items/MLB5634653549',headers=H,json={'status':'paused'})
L(acao='pausar',id='MLB5634653549',status=r.status_code,resp=r.text[:200] if r.status_code!=200 else '')
time.sleep(5)
for i,P in precos.items():
    b=requests.get(A+f'/items/{i}',headers=H).json();pr=requests.get(A+f'/items/{i}/prices',headers=H).json().get('prices',[])
    L(acao='conferencia',id=i,price=b.get('price'),esperado=P,promo=[x['amount'] for x in pr if x.get('type')=='promotion'])
L(acao='conferencia',id='MLB5634653549',status_item=requests.get(A+'/items/MLB5634653549',headers=H).json().get('status'))
json.dump(log,open('diag1112/exec_precos_log.json','w'),ensure_ascii=False,indent=1)
