# Rascunho (nada sobe para o ML): imagem "TIRE SUAS DÚVIDAS" com o FAQ que já está na descrição do anúncio.
import sys, json, urllib.request, os
from PIL import Image, ImageDraw, ImageFont, ImageOps
from rembg import remove, new_session
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'
sys.path.insert(0,S+'/refaz1212'); sys.path.insert(0,S)
import calc
OUT='/home/user/eletricista-barueri/entregas/objecao-1312/piloto'
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
Y=(245,196,0); K=(20,20,20); F=lambda p,s: ImageFont.truetype(p,s)
SES=new_session('u2net')
C=json.load(open(S+'/objecao_1312/coleta.json'))['itens']; FQ=json.load(open(S+'/objecao_1312/faq.json'))['desc']
def wrap(d,t,font,size,maxw):
    ws=t.split(); ls=[]; cur=''
    for w in ws:
        s=(cur+' '+w).strip()
        if d.textlength(s,font=F(font,size))<=maxw: cur=s
        else: ls.append(cur); cur=w
    if cur: ls.append(cur)
    return ls
def fit(d,t,font,size,maxw):
    while d.textlength(t,font=F(font,size))>maxw and size>22: size-=2
    return F(font,size)
import re
NAO_RESPONDE=re.compile(r'^(confira|confirme|consulte|pergunte|fale)',re.I)
NF=re.compile(r'nota fiscal|\bnota\b|garantia',re.I)
RISCO=re.compile(r'\boriginal\b|fabricante|certificad|homologad|garantid|\bmelhor\b|100 ?%|todo pedido|inmetro|anatel|\bnorma\b',re.I)
TOP_A=re.compile(r'^(quant|vem|vêm|acompanha)',re.I)
TOP_B=re.compile(r'medida|tamanho|largura|comprimento|dimens|marca|modelo|4x2|4x4|pot[êe]ncia',re.I)
TOP_D=re.compile(r'para que serve|serve para',re.I)
REV=json.load(open(S+'/objecao_1312/revisoes_brand_review.json'))
LOG=json.load(open(S+'/fotos_ml/subir_log.json')); M=json.load(open(S+'/fotos_ml/montados.json'))
TEM1012={k for k,v in LOG.items() if v.get('ok')}; TEMD={k for k,v in M.items() if any(f.endswith('-D.jpg') for f in v)}
def unid(t): return re.sub(r'(\d)(mm|cm|mAh|V|W|A|K)\b', r'\1 \2', t)
def seleciona(iid,faq):
    usados=[]; fora=[]; nf=None  # 12/12: Paulo confirmou que todo pedido sai com nota fiscal
    for q,a in faq:
        q,a=REV.get(iid,{}).get(q,[q,a])
        q,a=unid(q).replace(' no kit?','?'),unid(a).replace(' no kit.','.')
        tirar=None
        for g in REV.get('_global',[]):
            if g.get('id') and g['id']!=iid: continue
            if g.get('p') and not re.search(g['p'],q): continue
            if g.get('r') and not re.search(g['r'],a): continue
            if 'sub' in g: a=re.sub(g['r'],g['sub'],a); continue
            if g['novo'] is None: tirar=g['motivo']; break
            a=g['novo']
        if tirar: fora.append((q,a,'revisão (brand-review): '+tirar)); continue
        if NAO_RESPONDE.match(a.strip()): fora.append((q,a,'não responde a pergunta')); continue
        if NF.search(q):
            if iid in TEM1012: fora.append((q,a,'nota: já está na foto GARANTIA E NOTA de 10/12')); continue
            if re.search(r'^(vem com|tem) nota fiscal\?$',q,re.I): nf=('Vem com nota fiscal?','Sim, todo pedido sai com nota fiscal.',False); continue
            fora.append((q,a,'nota/garantia fora do padrão')); continue
        if RISCO.search(q+' '+a): fora.append((q,a,'alegação sem prova')); continue
        cob=iid in TEM1012 and bool(TOP_A.search(q) or TOP_B.search(q) or (iid in TEMD and TOP_D.search(q)))
        usados.append((unid(q),unid(a),cob))
    novos=[x for x in usados if not x[2]]; cob=[x for x in usados if x[2]]
    lista=novos+cob+([nf] if nf and usados else [])
    if len(lista)<2: return None,fora,'menos de 2 respostas válidas no FAQ'
    if iid in TEM1012 and not novos: return None,fora,'nada novo: as fotos de 10/12 já mostram essas respostas'
    return lista,fora,None
def slide(iid, faq0):
    faq,fora,motivo=seleciona(iid,faq0)
    if faq is None: return dict(id=iid,titulo=C[iid]['titulo'],status='pulado',motivo=motivo,fora=fora)
    src=f'{S}/objecao_1312/src/{iid}.jpg'
    if not os.path.exists(src):
        it=calc.G(f'/items/{iid}?attributes=pictures'); u=it['pictures'][0].get('secure_url') or it['pictures'][0]['url']
        urllib.request.urlretrieve(u.replace('-O.jpg','-F.jpg'), src)
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    cut=remove(im,session=SES); bb=cut.getbbox()
    cut=cut.crop(bb) if bb and (bb[2]-bb[0])*(bb[3]-bb[1])>=0.05*im.width*im.height else im.convert('RGBA')
    c=Image.new('RGB',(1200,1200),'white'); d=ImageDraw.Draw(c)
    d.rectangle((0,0,1200,190),fill=Y)
    d.text((600,80),'TIRE SUAS DÚVIDAS',font=fit(d,'TIRE SUAS DÚVIDAS',B,76,1120),fill=K,anchor='mm')
    d.text((600,152),'respostas antes de comprar',font=F(R,38),fill=K,anchor='mm')
    d.rectangle((0,1090,1200,1200),fill=K)
    d.text((600,1145),'Ficou com dúvida? Pergunte no anúncio',font=fit(d,'Ficou com dúvida? Pergunte no anúncio',B,40,1140),fill='white',anchor='mm')
    def caixa(bh):
        bw=560; r=min((bw-40)/cut.width,(bh-40)/cut.height); p=cut.resize((max(1,int(cut.width*r)),max(1,int(cut.height*r))),Image.LANCZOS)
        bx=Image.new('RGBA',(p.width+40,p.height+40),(0,0,0,0)); ImageDraw.Draw(bx).rounded_rectangle((0,0,bx.width-1,bx.height-1),radius=28,fill=(236,236,236,255))
        bx.paste(p,(20,20),p); return bx
    def monta(npar,bh,qs,as_):
        bx=caixa(bh); y=212+bx.height+30; lay=[]
        for q,a,_ in faq[:npar]:
            ql=wrap(d,q,B,qs,1060); al=wrap(d,a,R,as_,1060)
            lay.append((y,ql,al)); y+=len(ql)*(qs+8)+len(al)*(as_+8)+26
        return bx,lay,y
    ok=False
    for npar,bh,qs,as_ in [(3,380,46,42),(3,380,42,40),(3,300,46,42),(3,300,42,40),(3,260,40,38),(2,380,46,42),(2,300,42,40),(2,260,40,38)]:
        bx,lay,y=monta(npar,bh,qs,as_)
        if y<=1070 and len(lay)==min(npar,len(faq)): ok=True; break
    if not ok: return dict(id=iid,titulo=C[iid]['titulo'],status='pulado',motivo='texto não coube sem cortar',fora=fora)
    c.paste(bx,(600-bx.width//2,212),bx)
    for y,ql,al in lay:
        d.ellipse((40,y+qs//2-11,62,y+qs//2+11),fill=Y)
        for l in ql: d.text((80,y),l,font=F(B,qs),fill=K); y+=qs+8
        for l in al: d.text((80,y),l,font=F(R,as_),fill=(60,60,60)); y+=as_+8
    c.save(f'{OUT}/{iid}_duvidas.jpg',quality=92)
    return dict(id=iid,titulo=C[iid]['titulo'],status='gerado',pares=len(lay),fonte_pergunta=qs,ja_tem_fotos_1012=iid in TEM1012,texto=[(q,a,'repete foto de 10/12' if cob else 'novo') for q,a,cob in faq[:len(lay)]],fora=fora)
esc=[C[i] for i in ['MLB5634676291','MLB8102798902','MLB7790791294','MLB5372360149','MLB5372208763','MLB5372144435','MLB5372106907','MLB7797132200']]
res=[slide(v['id'],FQ[v['id']]['faq']) for v in esc]
json.dump(res,open(OUT+'/piloto.json','w'),ensure_ascii=False,indent=1)
import glob
for f in glob.glob(OUT+'/*_duvidas.jpg'): os.remove(f) if not any(r['id'] in f and r['status']=='gerado' for r in res) else None
gs=[r for r in res if r['status']=='gerado']
ims=[Image.open(f"{OUT}/{r['id']}_duvidas.jpg").resize((400,400)) for r in gs]
nc=3; nl=(len(ims)+nc-1)//nc
sh=Image.new('RGB',(nc*400+(nc+1)*10,nl*400+(nl+1)*10),'white')
for k,im in enumerate(ims): sh.paste(im,(10+(k%nc)*410,10+(k//nc)*410))
sh.save(OUT+'/prancha_piloto.jpg',quality=90)
for r in res: print(r['id'],r['status'],r.get('pares',''),r.get('motivo',''),'|',r['titulo'][:45])
