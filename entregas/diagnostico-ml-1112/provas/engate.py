import sys,os,requests,json;S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/';os.chdir(S);sys.path.insert(1,S);import mltok
H={'Authorization':'Bearer '+mltok.env['ML_TOKEN']};A='https://api.mercadolibre.com'
for i in ['MLB5626052037','MLB8069907944']:
    b=requests.get(A+f'/items/{i}',headers=H).json()
    print(i,b['title'],b['price'],b['status'],b['shipping'].get('free_shipping'),b['shipping'].get('logistic_type'),[(a['id'],a.get('value_name')) for a in b['attributes'] if 'PACKAGE' in a['id']],'visits?')
    print(requests.get(A+f'/users/3345968017/shipping_options/free?item_id={i}&verbose=true',headers=H).text[:300])
    print(requests.get(A+f'/items/{i}/visits/time_window?last=60&unit=day',headers=H).json().get('total_visits'))
