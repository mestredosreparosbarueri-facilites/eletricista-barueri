from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(s): return ImageFont.truetype(F,s)
W=1200
def fit(bg,im,box):
    x0,y0,x1,y1=box; im=im.copy(); r=min((x1-x0)/im.width,(y1-y0)/im.height); im=im.resize((max(1,int(im.width*r)),max(1,int(im.height*r))),Image.LANCZOS)
    bg.paste(im,(x0+((x1-x0)-im.width)//2,y0+((y1-y0)-im.height)//2),im)
def ctext(d,y,t,s,c='#111',x0=0,x1=W):
    w=d.textlength(t,font=f(s)); d.text((x0+((x1-x0)-w)/2,y),t,font=f(s),fill=c)
def band(d,t): d.rectangle([0,0,W,200],fill='#FF8C00'); ctext(d,62,t,76,'white')
def foot(d,t='Dúvida? Pergunte no anúncio'): d.rectangle([0,1070,W,W],fill='#1E1E1E'); ctext(d,1110,t,46,'white')
L=lambda n: Image.open(n).convert('RGBA')
cx=L('cx_w.png'); fita=L('fita_w.png')
FAM={'S':(L('int1_w.png'),L('tom10_w.png'),'Interruptor','Tomada 10A',['Interruptor 10 A 250 V','Tomada 2P+T 10 A','Linha Ouro branca 4x2','Placa já montada']),
     'T':(L('int1_w.png'),L('tom20_w.png'),'Interruptor','Tomada 20A',['Interruptor 10 A 250 V','Tomada 2P+T 20 A vermelha','Linha Ouro branca 4x2','Placa já montada']),
     'D':(L('int2_w.png'),L('tom2_w.png'),'Interr. duplo','Tomada dupla',['Interruptor 2 teclas simples','2 tomadas 2P+T 10 A','Linha Ouro branca 4x2','Placa já montada'])}
def kit(k):
    i,t,ni,nt,spec=FAM[k[0]]; n=int(k[1:]); out=[]
    # 1 capa
    im=Image.new('RGB',(W,W),'white'); fit(im,i,(60,40,560,780)); fit(im,t,(640,40,1140,780)); fit(im,cx,(80,790,560,1170)); fit(im,fita,(700,800,1060,1170)); out.append(im)
    # 2 o que vem
    im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'O QUE VEM NO KIT')
    cells=[(i,f'{n}x',ni),(t,f'{n}x',nt),(cx,f'{2*n}x','Caixa 4x2'),(fita,'1x','Fita 10 m')]
    for j,(img,q,lab) in enumerate(cells):
        x0=20+j*290; fit(im,img,(x0+20,240,x0+270,640)); ctext(d,665,q,64,'#FF8C00',x0,x0+290); ctext(d,750,lab,34,'#111',x0,x0+290)
    ctext(d,850,'Radial Ouro + caixinha Tramontina',42); ctext(d,915,'+ fita isolante Black+Decker 10 m',42)
    foot(d); out.append(im)
    # 3 specs
    im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'ESPECIFICAÇÕES'); fit(im,i,(60,240,560,700)); fit(im,t,(640,240,1140,700))
    for j,s in enumerate(spec): y=740+j*78; d.ellipse([200,y+8,240,y+48],fill='#FF8C00'); d.text((270,y),s,font=f(46),fill='#111')
    foot(d); out.append(im)
    # 4 caixa
    im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'CAIXINHA 4x2'); fit(im,cx,(200,240,1000,800))
    ctext(d,840,'Tramontina amarela, PVC, para embutir',44); ctext(d,910,'Uma para cada interruptor e tomada',44); foot(d); out.append(im)
    # 5 compra segura
    im=Image.new('RGB',(W,W),'white'); d=ImageDraw.Draw(im); band(d,'COMPRA SEGURA')
    for j,s in enumerate(['Nota fiscal em todo pedido','Envio de Barueri-SP','Garantia de fábrica','Produtos novos']):
        y=300+j*170; d.ellipse([150,y,210,y+60],fill='#FF8C00'); d.text((240,y+4),s,font=f(52),fill='#111')
    foot(d); out.append(im)
    for j,im in enumerate(out): im.save(f'{k}_{j+1}.jpg',quality=90)
    g=Image.new('RGB',(1000,200),'white')
    for j,im in enumerate(out): a=im.copy(); a.thumbnail((200,200)); g.paste(a,(j*200,0))
    return g
G=Image.new('RGB',(1000,200*3),'white')
for r,k in enumerate(['S3','T1','D10']): G.paste(kit(k),(0,r*200))
for k in ['S1','S5','S10','T3','T5','T10','D1','D3','D5']: kit(k)
G.save('prev_el.jpg')
