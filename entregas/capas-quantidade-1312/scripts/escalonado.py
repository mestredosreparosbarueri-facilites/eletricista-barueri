# Unipega 5: 3 atrás + 2 na frente (escalonado), para o frasco ficar maior. Quantidade continua 5.
from PIL import Image
O='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad/capa_qtd_1312'
W=1200; M=48
im=Image.open(O+'/cut/unipega.png').convert('RGBA')
ov=0.42; gx=0.06
h=int((W-2*M)/(2-ov)); s=h/im.height; w=int(im.width*s)
if 3*w+2*gx*w > W-2*M: w=int((W-2*M)/(3+2*gx)); s=w/im.width; h=int(im.height*s)
p=im.resize((w,h),Image.LANCZOS); g=int(gx*w)
tot_h=int(h*(2-ov)); y0=(W-tot_h)//2; x0=(W-(3*w+2*g))//2
can=Image.new('RGBA',(W,W),(255,255,255,255))
for j in range(3): can.alpha_composite(p,(x0+j*(w+g),y0))
for j in range(2): can.alpha_composite(p,(x0+(w+g)//2+j*(w+g),y0+int(h*(1-ov))))
can.convert('RGB').save(O+'/novas/MLB5626022551.jpg',quality=92)
from PIL import ImageChops
dif=ImageChops.difference(can.convert('RGB'),Image.new('RGB',(W,W),'white')).convert('L').point(lambda v:255 if v>8 else 0); bb=dif.getbbox()
print('ocupação',round(100*((bb[2]-bb[0])*(bb[3]-bb[1]))/(W*W)),'%', 'frasco',w,'x',h)
