import os,sys,uuid
exec(open('alertas/minimo.py').read())
D='cerge/star/'
if os.path.exists(D+'resposta.json'):sys.exit('ja enviado antes')
s,q=ml('GET','/catalog_suggestions/users/3345968017/quota',None);print('cota antes',s,q)
if s!=200 or not any(x['available']>0 for x in q['quota']):sys.exit('sem cota')
def up(f):
    b=uuid.uuid4().hex;d=open(f,'rb').read()
    body=(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(f)}"\r\nContent-Type: image/jpeg\r\n\r\n').encode()+d+f'\r\n--{b}--\r\n'.encode()
    r=urllib.request.Request('https://api.mercadolibre.com/pictures/items/upload',body,{'Authorization':'Bearer '+T,'Content-Type':'multipart/form-data; boundary='+b},method='POST')
    j=json.load(urllib.request.urlopen(r,timeout=40));print('foto',f,j['id'],j.get('max_size'));return j['id']
p=json.load(open(D+'payload.json'));p['pictures']=[{'id':up(D+f)} for f in p['pictures']];json.dump(p,open(D+'enviado.json','w'),ensure_ascii=False,indent=1)
s,r=ml('POST','/catalog_suggestions',p);print('ENVIO',s,(json.dumps(r,ensure_ascii=False) if isinstance(r,dict) else str(r))[:900])
if s in(200,201):
    json.dump(r,open(D+'resposta.json','w'),ensure_ascii=False);time.sleep(6)
    v=G('/catalog_suggestions/'+r['id']);print('RELIDO',v['id'],v['status'],v['title'],len(v['attributes']),'campos',len(v['pictures']),'fotos');print('valid',str(ml('GET',f"/catalog_suggestions/{r['id']}/validations",None))[:900])
print('cota depois',ml('GET','/catalog_suggestions/users/3345968017/quota',None))
