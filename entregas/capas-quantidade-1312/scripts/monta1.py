# Rascunho (nada sobe): capas 1200x1200, fundo branco, sem texto, com a quantidade vendida.
# Cada peça é a FOTO REAL do produto (do nosso anúncio), recortada e repetida N vezes. Não é imagem gerada por IA.
import json, math, os
from PIL import Image, ImageOps
from rembg import remove, new_session
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
SES=new_session('u2net'); W=1200; M=48
def cut(src, nome, crop=None):
    f=f'{O}/cut/{nome}.png'
    if os.path.exists(f): return Image.open(f)
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if crop: im=im.crop(crop)
    c=remove(im,session=SES)
    a=c.getchannel('A').point(lambda v: 0 if v<24 else v); c.putalpha(a)
    c=c.crop(c.getbbox()); c.save(f); return c
def grade(n, iw, ih, bw, bh, gap=0.05, rows=None):
    best=None
    for r in ([rows] if rows else range(1,n+1)):
        c=math.ceil(n/r)
        s=min(bw/(c*iw+(c-1)*gap*iw), bh/(r*ih+(r-1)*gap*ih))
        if best is None or s>best[0]: best=(s,r,c)
    return best
def cola(can, im, n, box, gap=0.05, rows=None):
    x0,y0,x1,y1=box; s,r,c=grade(n,im.width,im.height,x1-x0,y1-y0,gap,rows)
    p=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    gx,gy=int(gap*p.width),int(gap*p.height); tot_h=r*p.height+(r-1)*gy
    k=0
    for i in range(r):
        nr=min(c,n-k); tot_w=nr*p.width+(nr-1)*gx
        x=x0+((x1-x0)-tot_w)//2; y=y0+((y1-y0)-tot_h)//2+i*(p.height+gy)
        for j in range(nr): can.alpha_composite(p,(x+j*(p.width+gx),y)); k+=1
    return can
def capa_simples(nome, im, n, gap=0.05):
    can=Image.new('RGBA',(W,W),(255,255,255,255)); cola(can,im,n,(M,M,W-M,W-M),gap)
    can.convert('RGB').save(f'{O}/novas/{nome}.jpg',quality=92); return f'{O}/novas/{nome}.jpg'
src=lambda i,n: f'{O}/src/{i}/{n}.jpg'
out={}
# A) um produto, N unidades
uni=cut(src('MLB5626022551',0),'unipega')
for i,n in [('MLB5626022577',3),('MLB5626022551',5),('MLB8069935732',10)]: out[i]=(capa_simples(i,uni,n),n)
cx=cut(src('MLB5626052633',0),'caixa4x2_tramontina')
out['MLB5626052633']=(capa_simples('MLB5626052633',cx,25),25)
lus=cut(src('MLB5549753293',0),'luster')
for i,n in [('MLB5549753293',5),('MLB5601408633',3)]: out[i]=(capa_simples(i,lus,n),n)
out['MLB5626021823']=(capa_simples('MLB5626021823',cut(src('MLB5626021823',0),'sifao_flexbrasil'),5),5)
out['MLB8069907944']=(capa_simples('MLB8069907944',cut(src('MLB8069907944',0),'engate_krona'),3),3)
out['MLB5626023511']=(capa_simples('MLB5626023511',cut(src('MLB5626023511',0),'tomada_ext_radial'),3),3)
out['MLB5626051863']=(capa_simples('MLB5626051863',cut(src('MLB5626051863',7),'interruptor_ilumi'),5),5)
out['MLB5626078323']=(capa_simples('MLB5626078323',cut(src('MLB5626078323',0),'lampada_mundilux'),2),2)
json.dump(out,open(f'{O}/novas_A.json','w'),indent=1); print('A ok',len(out))
