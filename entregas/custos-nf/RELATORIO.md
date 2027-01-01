# Registro de custos pelas notas de entrada (12/12/2026)

Fontes: 30 NF-e de compra em XML para o CNPJ 64.521.657/0001-87 (27 Barueri Atacadista, 3 Martins). Conferido contra o Gmail: as 27 da Barueri batem; nenhuma outra NF de fornecedor por e-mail. Bling: 0 notas de entrada. Stackin (SEFAZ): sem acesso (precisa novo login).

## Regra do custo oficial (`registro.py`)
1. Custo = total do item na NF (produto - desconto + IPI + ST + frete + outras) / quantidade.
2. Base = NF mais recente; se ela foi compra avulsa (1-2 peças) e existe compra maior, vale a compra maior (lote do estoque).
3. Steck: sempre a NF Martins (regra do Paulo, 12/12).
4. NF por embalagem (cento, caixa, kg) é dividida pela quantidade da embalagem.
5. Diferença acima de 30% entre notas do mesmo produto vira alerta CONFERIR.

## Notas lidas

| NF | Data | Fornecedor | Valor |
|---|---|---|---|
| 1028582 | 2026-07-15 | BARUERI ATACADISTA | 221.90 |
| 1040274 | 2026-08-21 | BARUERI ATACADISTA | 1467.13 |
| 1042462 | 2026-08-28 | BARUERI ATACADISTA | 463.77 |
| 1043781 | 2026-09-03 | BARUERI ATACADISTA | 781.50 |
| 1044188 | 2026-09-04 | BARUERI ATACADISTA | 257.06 |
| 1045301 | 2026-09-09 | BARUERI ATACADISTA | 141.95 |
| 1048629 | 2026-09-18 | BARUERI ATACADISTA | 402.29 |
| 1049854 | 2026-09-23 | BARUERI ATACADISTA | 1132.46 |
| 1055379 | 2026-10-13 | BARUERI ATACADISTA | 911.62 |
| 1060392 | 2026-10-28 | BARUERI ATACADISTA | 1452.91 |
| 1060671 | 2026-10-29 | BARUERI ATACADISTA | 162.40 |
| 1061536 | 2026-11-03 | BARUERI ATACADISTA | 218.40 |
| 1061986 | 2026-11-04 | BARUERI ATACADISTA | 1154.85 |
| 1064948 | 2026-11-12 | BARUERI ATACADISTA | 894.34 |
| 1066964 | 2026-11-18 | BARUERI ATACADISTA | 727.84 |
| 1067141 | 2026-11-19 | BARUERI ATACADISTA | 580.16 |
| 1067509 | 2026-11-23 | BARUERI ATACADISTA | 1509.83 |
| 1067663 | 2026-11-23 | BARUERI ATACADISTA | 448.55 |
| 5832529 | 2026-11-24 | MARTINS | 538.05 |
| 1068621 | 2026-11-25 | BARUERI ATACADISTA | 822.20 |
| 3055276 | 2026-11-25 | MARTINS | 541.71 |
| 3055277 | 2026-11-25 | MARTINS | 185.09 |
| 1068822 | 2026-11-26 | BARUERI ATACADISTA | 291.38 |
| 1069244 | 2026-11-27 | BARUERI ATACADISTA | 891.88 |
| 1069679 | 2026-11-30 | BARUERI ATACADISTA | 217.85 |
| 1070199 | 2026-12-01 | BARUERI ATACADISTA | 34.20 |
| 1071177 | 2026-12-03 | BARUERI ATACADISTA | 311.10 |
| 1072761 | 2026-12-09 | BARUERI ATACADISTA | 557.49 |
| 1073269 | 2026-12-10 | BARUERI ATACADISTA | 787.60 |
| 1073386 | 2026-12-10 | BARUERI ATACADISTA | 1020.88 |

## FluxoPro diferente da NF (por EAN, >5%): 11

| EAN | Produto no FP | Custo FP | Custo NF | NF | Data |
|---|---|---|---|---|---|
| 7893401194750 | Disjuntor Bipolar Steck 50A Curva C 3kA Trilho DIN | 34.2 | 19.47 | 5832529 | 2026-11-24 |
| 7893401194736 | Disjuntor Bipolar Steck 32A Curva C 3kA Trilho DIN | 30.5 | 19.91 | 5832529 | 2026-11-24 |
| 7898195645013 | Tomada sistema X sobrepor 10A Radial | 4.65 | 6.5 | 1064948 | 2026-11-12 |
| 7891040364183 | Fita dupla face 3m vhb rolo 12m | 13.9 | 11.4 | 1071177 | 2026-12-03 |
| 7894061002065 | Sifão copo Luconi sanfonado universal com anel PVC | 8.9 | 11.2 | 1072761 | 2026-12-09 |
| 7898641158012 | Disjuntor monopolar Elitek ED31 32A curva C 3kA | 7.99 | 6.7 | 1040274 | 2026-08-21 |
| 7898641158005 | Disjuntor monopolar Elitek ED31 25A curva C 3kA | 7.99 | 6.7 | 1040274 | 2026-08-21 |
| 7898641157978 | Disjuntor monopolar Elitek ED31 10A curva C 3kA | 7.99 | 6.7 | 1040274 | 2026-08-21 |
| 7898638308628 | Estilete ranger | 2.8 | 3.2 | 1055379 | 2026-10-13 |
| 7898641158029 | Disjuntor monopolar Elitek ED31 40A curva C 3kA | 7.99 | 7.2 | 1040274 | 2026-08-21 |
| 7898641158135 | Disjuntor bipolar Elitek ED32 40A curva C 3kA | 22 | 24.2 | 1040274 | 2026-08-21 |

## Itens do FluxoPro com estoque e SEM EAN e sem nota encontrada: 67 (custo PROVISÓRIO)

- Detector de tensão Sparta prata (FP 6.1, estoque 6.0)
- Detector de tensão Sparta 1308555 luminoso preto (FP 6.1, estoque 2.0)
- Disjuntor Elitek termomagnético MDW ED6 (FP 22.9, estoque 2.0)
- Disjuntor monopolar ED6 6A a 63A (anúncio multi-amperagem) (FP 10.99, estoque 1.0)
- Conjunto 4x2 Radial Pollar interruptor paralelo + tomada 10A (FP 12.99, estoque 3.0)
- Módulo Radial branco interruptor paralelo (FP 8.062, estoque 1.0)
- Interruptor simples Sistema X Ilumi branco com placa 317 (FP 6.45, estoque 3.0)
- Testador de voltagem 110-460V Brasfort (FP 12.0, estoque 2.0)
- Bucha fixação USAF com anel 8mm (FP 0.0262, estoque 20000)
- Bucha fixação USAF com anel 6mm (FP 0.0169, estoque 20000)
- Luminária LED Black+Decker sobrepor quadrada branca 24W 3000K (FP 26.5, estoque 5.0)
- Plafon led 24w de embutir 6500K 28x28 Blumenau  (FP 21.6, estoque 1000)
- Cabo flexível Cobrecom preto 6mm  (FP 1.59, estoque 100.0)
- FITA ISOLANTE B D 05MTS – pacote com 10 rolos (FP 13.8, estoque 1.0)
- FITA ISOLANTE ADELBRAS 19 X 05MT – pacote com 10 rolos (FP 15.0, estoque 1.0)
- Veda Rosca Gool Firlon  (FP 7.99, estoque 8.0)
- Plafon para embutir 18w 3000k Black Decker  (FP 21.1, estoque 4.0)
- Plafont de sobrepor 18w 6500k alut (FP 15.45, estoque 10.0)
- Pilha tipo bateria 9v black + decker  (FP 12.0, estoque 2.0)
- Pilha AAAX4 BLACK+DECKER  (FP 9.42, estoque 4.0)
- Fita led 5m 12v 6500k d&l light  (FP 9.99, estoque 3.0)
- Ralo inox western 09cm (FP 4.4, estoque 2.0)
- Ralo inox western 07cm  (FP 3.3, estoque 2.0)
- Alicate univesal emtop (FP 24.9, estoque 1.0)
- Alicate decapador stafer  (FP 35.8, estoque 1.0)
- Interruptor simples cerge 4x2 cerge  (FP 4.45, estoque 1.0)
- Tomada puglin macho 10A lustes (FP 3.99, estoque 4.0)
- Valvula para pia americana japones  (FP 4.99, estoque 1.0)
- Torneira de bancada green faucet  (FP 19.9, estoque 1.0)
- Conjunto espelho campainha radial  (FP 5.99, estoque 1.0)
- Interruptor simples radial sistema x (FP 4.45, estoque 1.0)
- Tomada + interruptor duplo sistema x radial (FP 6.99, estoque 2.0)
- Interruptor simples sistema x lumi (FP 3.99, estoque 12.0)
- Interruptor simples cerge  (FP 4.45, estoque 3.0)
- Interruptor duplo cerge  (FP 5.99, estoque 5.0)
- Conjunto tomada  10A + imterruptor duplo radiao  (FP 8.99, estoque 1.0)
- Disjuntor lukma bipolar 64A curva c (FP 21.9, estoque 3.0)
- Cifão krona 70cm universal  (FP 4.99, estoque 2000.0)
- Conector Wago 3 posições  (FP 0.48, estoque 30.0)
- Plafon Black Decker 18W sobrepor  (FP 21.1, estoque 4.0)
- Plafon black Decker 24 W Sobrepor  (FP 26.2, estoque 1.0)
- Conjunto Interputor de Campainha Radial  (FP 3.99, estoque 1.0)
- Conjunto sistema X sobrepor tomada +Interptor Ilumine  (FP 7.99, estoque 1.0)
- Conjunto sistema X Interptor simples  (FP 6.0, estoque 1.0)
- Conjunto interruptor duplo  Radial (FP 9.99, estoque 1000.0)
- Conjunto tomada 20A Módulo vermelho  (FP 8.99, estoque 4.0)
- Conjunto Interputor uma tecla Radial (FP 7.2, estoque 5.0)
- Suporte para TV universal até 100p Brasforma (FP 9.2, estoque 1.0)
- Torneira metal para máquina lavar duas saidas alpha (FP 30.0, estoque 2.0)
- Chuveiro Zagonel Ideale 6800W 220V 4T (FP 70.0, estoque 1.0)
- Spot Led 6w redondo embutir 6500k blumenau  (FP 6.2, estoque 2.0)
- Plafon led 24W sobrepor 6500k 28x28 Blumenau  (FP 22.0, estoque 1000)
- Plafon de embutir 18W 6500k 22X22 Blumenau  (FP 13.3, estoque 1000)
- Plafon led sobrepor 12W 6500k 16X16 Blumenal (FP 10.3, estoque 948.0)
- QDC de distribuição para 2 disjuntores din- Lumi  (FP 15.0, estoque 1.0)
- Abraçadeira para infra de PVC 1/2 (FP 1.98, estoque 21.0)
- Plafon Elgin Bivolt 6500k de embutir  (FP 31.0, estoque 1.0)
- Plafon led 20x 20 6500 k bivolt Avant de sobrepor  (FP 15.0, estoque 10.0)
- Torneira para tanque aço inoxidável parede , duas saídas para máquina de lavar  (FP 29.0, estoque 1.0)
- Torneira de aço inoxidável de Bancada Pia ou Lavatório  (FP 29.0, estoque 1.0)
- Pente Barramento 63A (FP 31.79, estoque 1.0)
- Veda Rosca Hydro  10m (FP 2.1, estoque 8.0)
- Sifão sanfonado Pia e lavatório / Universal 70cm flz brasil (FP 3.92, estoque 1000.0)
- Caixa para dois disjuntores Steck  (FP 20.0, estoque 1.0)
- IDR , tetra Polar seteck 63A (FP 140.0, estoque 1.0)
- Ducha Loren Shower Ultra Lorenzetti 7500w 220V (FP 117.31, estoque 1.0)
- Lâmpada led Bulbo 15W 6500k bivolt Mundilux (FP 3.22, estoque 10.0)
