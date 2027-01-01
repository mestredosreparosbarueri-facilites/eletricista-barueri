# Casamento manual FP (sem EAN) -> linha da NF, conferido item a item em 12/12/2026
import json
d=json.load(open('custo_oficial.json'));by={v['desc']:v for v in d.values()}
fs={r['fp_id'][-6:]:r for r in json.load(open('fp_sem_ean_casamento.json')) if not r['nf_desc']}
C={ # fp_id_suffix: (descricao NF, fator embalagem, certeza)
'80a381':('CHAVE TESTE DIGITAL SPARTA 12A220V',1,'certo'),'80a380':('CHAVE TESTE DIGITAL SPARTA 12A220V',1,'certo'),
'2487aa':('MODULO RAD.BRANCA 1INT.PARALELO',1,'certo'),'2dce97':('SIST X ILUMI BC.C/P 1 INT.SIMPL-317',1,'certo'),
'e3144d':('TESTE VOLTAG.ELETRIC 110-460V BRASF',1,'certo'),'075d08':('BUCHA FIXACAO USAF C/ANEL 08 C/1000',1000,'certo'),
'986655':('BUCHA FIXACAO USAF C/ANEL 06 C/1000',1000,'certo'),'1e095b':('LUM.LED B D SOB ECO BR QDR 24W 3.0K',1,'certo'),
'925d3f':('LUM.LED PLAY EMB.QD.24W 6.5K BCA',1,'certo'),'3939f4':('FITA ISOLANTE B D 05MTS',0.1,'certo'),
'b170da':('FITA ISOLANTE ADELBRAS 19 X 05MT',0.1,'certo'),'2dc255':('LUM.LED B D SOB QDR 18W 3000K',1,'certo'),
'd88ebe':('LUM.LED B D SOB QDR 18W 3000K',1,'confirmar: FP diz EMBUTIR, NF diz SOBREPOR'),
'33fa5c':('PILHA B D ULTRA BATERIA 09V 6LR61',1,'certo'),'f80e97':('PILHA B D ULTRA ALKALIN.AAA LR3 C/4',1,'certo'),
'c5a2c0':('RALO DE PIA INOX WESTERN 90MM',1,'certo'),'c896ae':('RALO DE PIA INOX WESTERN 72MM',1,'certo'),
'f5e9b4':('ALIC PVC UNIVERSAL EMTOP 8',1,'certo'),'465d48':('ALIC P/DESENC.FIOS STARFER PRO',1,'certo'),
'bccd80':('CONJ.CERGE 1 INT. SIMPLES-7000',1,'certo'),'283537':('CONJ.CERGE 1 INT. SIMPLES-7000',1,'certo'),
'122970':('CONJ.CERGE 2 INT. SIMPLES-7002',1,'certo'),'511dcb':('PINO MACHO 2P T LUSTER 10A - 2064',1,'confirmar: 2P+T (3,20) ou 2P (2,25)'),
'f3707d':('VALVULA PLAST AMERIC.ABS CR.OVERTIM',1,'confirmar: FP diz "japones"'),
'a9eb16':('SIST X RADIAL C/PL 2S 1TOM.10A-117',1,'certo'),'e282da':('SIST X ILUMI BC.C/P 1 INT.SIMPL-317',1,'certo'),
'95c5f9':('CONJ RADIAL OURO BCA 2INT 1TOM',1,'certo'),'0f8291':('DISJUNTOR LUKMA 2P 63A-34020',1,'certo'),
'd02725':('SIFAO SANF.KRONA UNIVERSAL PVC',1,'certo'),'de9459':('LUM.LED B D SOB ECO BR QDR 24W 3.0K',1,'certo'),
'018273':('SIST X ILUMI BC.C/P 1SIMP T.10A-200',1,'certo'),'a26462':('SIST X ILUMI BC.C/P 1 INT.SIMPL-317',1,'certo'),
'4c7799':('CONJ RADIAL OURO BCA 2INT.SIMPLES',1,'certo'),'052b6f':('CONJ RADIAL OURO BCA 1TOM.20A VRM',1,'certo'),
'b10724':('CONJ RADIAL OURO BCA 1INT.SIMPLES',1,'certo'),'fad1dd':('SUPORTE TV LED BRASF.UNV.10A90-U951',1,'confirmar: FP diz ate 100p, NF 10 a 90p'),
'c892b5':('TORN MAQ ALPHA 1131 1/4 C23',1,'confirmar: FP 30,00 x NF 56,50'),
'2d98b3':('SPOT LED EMB RD BR.BLUMENAU 6W 6.5K',1,'certo'),'75ab3b':('LUM.LED PLAY SOB.QD.24W 6.5K BCA',1,'certo'),
'6bc1a5':('LUM.LED PLAY EMB.QD.18W 6.5K BCA',1,'certo'),'87c61a':('LUM.LED PLAY SOB.QD.12W 6.5K BCA',1,'certo'),
}
ok=[];falta=[]
for k,r in fs.items():
    if k in C:
        nd,f,cert=C[k];v=by[nd];c=round(v['custo_oficial']/f,4)
        ok.append({**r,'nf_desc':nd,'custo_nf':c,'nf':v['fonte_nf'],'data':v['fonte_data'],'certeza':cert,'diverge':abs((r['fp_custo'] or 0)-c)/c>0.05})
    else: falta.append(r)
json.dump({'casados':ok,'sem_nota':falta},open('mapa_manual.json','w'),ensure_ascii=False,indent=1)
print('casados',len(ok),'| iguais',sum(1 for x in ok if not x['diverge']),'| diferentes',sum(1 for x in ok if x['diverge']),'| sem nota',len(falta))
print('--- DIFERENTES');[print(x['fp_nome'][:46],'|FP',x['fp_custo'],'|NF',x['custo_nf'],x['nf'],x['data'],'|',x['certeza']) for x in ok if x['diverge']]
print('--- SEM NOTA');[print(x['fp_nome'][:60],'|FP',x['fp_custo'],'|estoque',x['qtd']) for x in falta]
