import json,sys
TIT={'S1':"Kit Interruptor Simples E Tomada 10a Radial Ouro Caixa 4x2",'S3':"Kit 3 Interruptores Simples E 3 Tomadas 10a Radial Caixa 4x2",'S5':"Kit 5 Interruptores Simples E 5 Tomadas 10a Radial Caixa 4x2",'S10':"Kit 10 Interruptores Simples E 10 Tomadas 10a Radial Caixa",
'T1':"Kit Interruptor Simples E Tomada 20a Radial Ouro Caixa 4x2",'T3':"Kit 3 Interruptores E 3 Tomadas 20a Radial Ouro Caixa 4x2",'T5':"Kit 5 Interruptores E 5 Tomadas 20a Radial Ouro Caixa 4x2",'T10':"Kit 10 Interruptores E 10 Tomadas 20a Radial Ouro Caixa 4x2",
'D1':"Kit Interruptor Duplo E Tomada Dupla Radial Ouro Caixa 4x2",'D3':"Kit 3 Interruptores Duplos E 3 Tomadas Duplas Radial Caixa",'D5':"Kit 5 Interruptores Duplos E 5 Tomadas Duplas Radial Caixa",'D10':"Kit 10 Interruptores Duplos E 10 Tomadas Duplas Radial 4x2"}
FAM={'S':dict(i='interruptor simples',ip='interruptores simples',t='tomada 2P+T 10A',tp='tomadas 2P+T 10A',ie='Interruptor simples 1 tecla, 10 A 250 V, com placa 4x2 (Radial 1809.002)',te='Tomada 2 polos + terra 10 A, com placa 4x2 (Radial 1809113)'),
'T':dict(i='interruptor simples',ip='interruptores simples',t='tomada 2P+T 20A vermelha',tp='tomadas 2P+T 20A vermelhas',ie='Interruptor simples 1 tecla, 10 A 250 V, com placa 4x2 (Radial 1809.002)',te='Tomada 2 polos + terra 20 A, módulo vermelho, com placa 4x2 (Radial 1809376)'),
'D':dict(i='interruptor duplo (2 teclas simples)',ip='interruptores duplos (2 teclas simples cada)',t='tomada dupla 2P+T 10A',tp='tomadas duplas 2P+T 10A',ie='Interruptor duplo: 2 teclas simples distanciadas, com placa 4x2 (Radial 1809035)',te='Tomada dupla: 2 tomadas 2 polos + terra 10 A distanciadas, com placa 4x2 (Radial 1809117)')}
def desc(k):
    f=FAM[k[0]]; n=int(k[1:]); c=2*n
    q=lambda s,p: (f'1 {s}' if n==1 else f'{n} {p}')
    nm={'S':'tomada 10A','T':'tomada 20A','D':'tomada dupla'}[k[0]]; ni={'S':'interruptor simples','T':'interruptor simples','D':'interruptor duplo'}[k[0]]
    intro=f"Kit interruptor e kit tomada em um só pedido, para instalação nova ou reforma elétrica ({ni} + {nm} com caixa 4x2). Material elétrico: {q(f['i'],f['ip'])} e {q(f['t'],f['tp'])} Radial linha Ouro branca 4x2, com {c} caixinhas de luz 4x2 Tramontina para embutir. Acompanha 1 fita isolante preta Black+Decker."
    if k[0]=='T': uso="A tomada 20A vermelha é a indicada para aparelhos de maior potência na cozinha e na área de serviço."
    elif k[0]=='D': uso="O conjunto duplo comanda dois pontos de luz no mesmo lugar e libera duas tomadas em uma única caixa."
    else: uso="Tomada e interruptor para os pontos do dia a dia: sala, quarto, corredor."
    return f"""{intro}

Características
- {q('conjunto de interruptor','conjuntos de interruptor')} e {q('conjunto de tomada','conjuntos de tomada')} Radial linha Ouro, cor branca, já com placa 4x2
- {c} caixinhas de luz 4x2 Tramontina amarelas, de PVC, para embutir na parede (caixa 4x2): uma caixa para o interruptor e outra para a tomada
- {uso}
- Acompanha 1 fita isolante Black+Decker preta 18 mm x 10 m para isolar as emendas

Especificações técnicas
- {f['ie']}
- {f['te']}
- Caixinha de luz 4x2 Tramontina, PVC, cor amarela, modelo 20298000
- Fita isolante Black+Decker preta, 18 mm x 10 m

O que vem no kit
- {q(f['i'],f['ip'])} Radial Ouro branco com placa
- {q(f['t'],f['tp'])} Radial Ouro branca com placa
- {c} caixinhas de luz 4x2 Tramontina
- 1 fita isolante Black+Decker preta 10 m

Perguntas frequentes
P: Quantas caixinhas vêm no kit?
R: {c} caixinhas 4x2 Tramontina, uma para cada interruptor e uma para cada tomada.
P: As placas já vêm junto?
R: Sim, interruptor e tomada vêm montados em conjunto com placa 4x2.
P: Tem nota fiscal?
R: Sim, todo pedido sai com nota fiscal.

Observações
Produtos novos. Garantia de fábrica de 90 dias. Instalação elétrica deve ser feita por profissional qualificado e com o disjuntor desligado. Enviado pela Loja Mestre dos Reparos, de Barueri-SP, com nota fiscal. Ficou com dúvida? Pergunte aqui no anúncio antes de comprar.
"""
if __name__=='__main__':
    for k in TIT: open(f'desc_{k}.txt','w').write(desc(k))
    json.dump(TIT,open('titulos.json','w'),ensure_ascii=False,indent=1)
    print(open('desc_S3.txt').read()); print(open('desc_D1.txt').read()[:700])
