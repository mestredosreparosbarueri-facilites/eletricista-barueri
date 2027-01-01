import sys,json,collections
sys.path.insert(0,'.')
from mltok import tok,get
t,u=tok()
# pedidos 90 dias
out=[];off=0
while True:
    r=get(f"/orders/search?seller={u}&order.date_created.from=2026-09-13T00:00:00.000-03:00&sort=date_desc&limit=50&offset={off}",t)
    res=r.get('results',[]); out+=res
    off+=50
    if off>=r.get('paging',{}).get('total',0) or not res: break
sem=collections.OrderedDict()
import datetime
for o in out:
    if o.get('status')!='paid': continue
    d=datetime.date.fromisoformat(o['date_created'][:10])
    wk=(d-datetime.timedelta(days=d.weekday())).isoformat()
    s=sem.setdefault(wk,[0,0.0,set()])
    s[0]+=1; s[1]+=o.get('total_amount',0)
    for it in o['order_items']: s[2].add(it['item']['id'])
print("PEDIDOS PAGOS ML por semana (seg):")
for k in sorted(sem): print(k, sem[k][0], round(sem[k][1],2), "anuncios distintos:",len(sem[k][2]))
v=get(f"/users/{u}/items_visits/time_window?last=90&unit=day",t)
vs=collections.defaultdict(int)
for x in v.get('results',[]):
    d=datetime.date.fromisoformat(x['date'][:10]); wk=(d-datetime.timedelta(days=d.weekday())).isoformat(); vs[wk]+=x['total']
print("VISITAS ML por semana:")
for k in sorted(vs): print(k, vs[k])
json.dump({'orders':out,'visits':v},open('plano1212/ml_trend.json','w'))
