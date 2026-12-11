import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
for i in ['MLB7790693568','MLB7859928622','MLB7796737748']:
    j=requests.get(A+f'/items/{i}/prices',headers=H,timeout=30).json()
    print(i,[(p.get('type'),p.get('amount'),(p.get('conditions') or {}).get('min_purchase_unit'),(p.get('conditions') or {}).get('context_restrictions')) for p in j.get('prices',[])])
