# Rascunho (nada sobe): capas dos 12 kits Radial com a caixa 4x2 CERTA (foto do nosso anúncio MLB5626052633)
# e a quantidade do kit: n interruptores, n tomadas, 2n caixas, 1 fita.
import json, sys
from PIL import Image
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
sys.path.insert(0,O); 
exec(open(O+'/monta1.py').read().split("src=lambda")[0])  # reaproveita cut/grade/cola/W/M
E=S+'/k1112b/el/'
P={k:Image.open(E+k+'_w.png').convert('RGBA') for k in ['int1','int2','tom10','tom20','tom2','fita']}
cx=Image.open(O+'/cut/caixa4x2_tramontina.png').convert('RGBA')
FAM={'S':('int1','tom10'),'T':('int1','tom20'),'D':('int2','tom2')}
d=json.load(open(O+'/escopo.json')); out={}
for i,v in d.items():
    s=v['sku'] or ''
    if not (s.startswith('KIT-') and s.endswith('-1112') and s[4] in FAM and s[5:-5].isdigit()): continue
    f,n=s[4],int(s[5:-5]); a,b=FAM[f]
    can=Image.new('RGBA',(W,W),(255,255,255,255))
    if n==1:
        cola(can,P[a],1,(M,M,W//2-10,int(.56*W))); cola(can,P[b],1,(W//2+10,M,W-M,int(.56*W)))
        cola(can,cx,2,(M,int(.60*W),int(.72*W),W-M),gap=.08); cola(can,P['fita'],1,(int(.75*W),int(.64*W),W-M,W-M))
    elif n>=10:
        cola(can,P[a],n,(M,M,W-M,int(.20*W)),gap=.06,rows=1); cola(can,P[b],n,(M,int(.215*W),W-M,int(.37*W)),gap=.06,rows=1)
        cola(can,cx,2*n,(M,int(.40*W),int(.80*W),W-M),gap=.08,rows=4); cola(can,P['fita'],1,(int(.83*W),int(.58*W),W-M,int(.82*W)))
    else:
        cola(can,P[a],n,(M,M,W-M,int(.30*W)),gap=.06,rows=1); cola(can,P[b],n,(M,int(.31*W),W-M,int(.58*W)),gap=.06,rows=1)
        cola(can,cx,2*n,(M,int(.61*W),int(.79*W),W-M),gap=.08); cola(can,P['fita'],1,(int(.82*W),int(.68*W),W-M,int(.92*W)))
    f_out=f'{O}/novas/{i}.jpg'; can.convert('RGB').save(f_out,quality=92); out[i]=(f_out,n)
json.dump(out,open(O+'/novas_B.json','w'),indent=1); print('B ok',len(out),sorted((d[k]['sku'] for k in out)))
