from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(s): return ImageFont.truetype(F,s)
W=1200
def paste_fit(bg,im,box):
    x0,y0,x1,y1=box; im=im.copy(); r=min((x1-x0)/im.width,(y1-y0)/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    x=x0+((x1-x0)-im.width)//2; y=y0+((y1-y0)-im.height)//2
    bg.paste(im,(x,y),im if im.mode=='RGBA' else None)
def ctext(d,y,t,s,c='#111'):
    w=d.textlength(t,font=f(s)); d.text(((W-w)/2,y),t,font=f(s),fill=c)
def band(d,t):
    d.rectangle([0,0,W,200],fill='#FF8C00'); ctext(d,62,t,80,'white')
def foot(d,t='Dúvida? Pergunte no anúncio'):
    d.rectangle([0,1070,W,W],fill='#1E1E1E'); ctext(d,1110,t,46,'white')
sif=Image.open('flx_w.png').convert('RGBA'); ved=Image.open('veda_w2.png').convert('RGBA'); chv=Image.open('chv_w.png').convert('RGBA')
# 1 capa: fundo branco, sem texto
im=Image.new('RGB',(W,W),'white')
paste_fit(im,sif,(10,20,740,720)); paste_fit(im,chv,(690,20,1190,760)); paste_fit(im,ved,(380,690,840,1185))
im.save('H2_1.jpg',quality=92)
# 2 o que vem
im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'O QUE VEM NO KIT')
cells=[(sif,'1x Sifão sanfonado','universal até 72 cm'),(ved,'1x Veda rosca','18 mm x 10 m'),(chv,'1x Chave lavatório','8 em 1 Starfer')]
xs=[(20,400),(410,790),(800,1180)]
for (img,a,b),(x0,x1) in zip(cells,xs):
    paste_fit(im,img,(x0+10,230,x1-10,700))
    for yy,t,s in [(725,a,38),(780,b,34)]:
        w=d.textlength(t,font=f(s)); d.text((x0+((x1-x0)-w)/2,yy),t,font=f(s),fill='#111')
d.rectangle([60,860,1140,1010],fill='#1E1E1E'); ctext(d,905,'+ 1 JOGO DE CHAVES (3 PEÇAS)',52,'white')
foot(d); im.save('H2_2.jpg',quality=92)
# 3 infografico do sifão (fabricante)
im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'SIFÃO UNIVERSAL'); paste_fit(im,sif,(60,240,1140,760))
ctext(d,800,'Sanfonado e extensível até 72 cm',46); ctext(d,870,'Pia, lavatório e tanque',46); ctext(d,940,'Acompanha porca de redução',46)
foot(d); im.save('H2_3.jpg',quality=92)
# 4 chave em uso / detalhe
a=Image.open('chv_1.jpg').convert('RGB').resize((W,W),Image.LANCZOS); a.save('H2_4.jpg',quality=92)
# 5 acompanha
im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'ACOMPANHA')
ctext(d,300,'Junto com o kit:',56); ctext(d,430,'1 JOGO DE CHAVES',64); ctext(d,560,'COM 3 PEÇAS',64)
foot(d); im.save('H2_5.jpg',quality=92)
# 6 compra segura
im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'COMPRA SEGURA')
for i,t in enumerate(['Nota fiscal em todo pedido','Envio de Barueri-SP','Garantia de fábrica','Produtos novos']):
    y=300+i*170; d.ellipse([150,y,210,y+60],fill='#FF8C00'); d.text((240,y+4),t,font=f(52),fill='#111')
foot(d); im.save('H2_6.jpg',quality=92)
g=Image.new('RGB',(1200,800),'white')
for n in range(6): t=Image.open(f'H2_{n+1}.jpg'); t.thumbnail((400,400)); g.paste(t,((n%3)*400,(n//3)*400))
g.save('prevH2.jpg')
