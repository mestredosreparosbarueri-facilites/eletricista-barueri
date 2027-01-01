# Aumenta o produto nas capas com pouca ocupação (sobreposição leve entre linhas/colunas; a quantidade não muda).
import json
from PIL import Image
S='/tmp/claude-0/-home-user/c1005c76-a673-5098-abd3-91484edaeaa4/scratchpad'; O=S+'/capa_qtd_1312'
exec(open(O+'/monta1.py').read().split("src=lambda")[0])
def capa(nome, im, n, rows, gap):
    can=Image.new('RGBA',(W,W),(255,255,255,255)); cola(can,im,n,(M,M,W-M,W-M),gap,rows)
    can.convert('RGB').save(f'{O}/novas/{nome}.jpg',quality=92)
cut_=lambda n: Image.open(f'{O}/cut/{n}.png').convert('RGBA')
capa('MLB5626022551',cut_('unipega'),5,2,0.04)        # 3 + 2
capa('MLB8069907944',cut_('engate_krona'),3,3,-0.22)  # 3 mangueiras, uma sobre a outra
capa('MLB5626078323',cut_('lampada_mundilux'),2,1,-0.06)
capa('MLB5549753293',cut_('luster'),5,2,0.0)
print('ok')
