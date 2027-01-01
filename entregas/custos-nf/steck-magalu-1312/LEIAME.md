# Steck: preços com a compra Magalu (13/12/2026, só leitura, NADA alterado)

Pedido do Paulo (13/12): "Valores dos disjuntores Steck vão baixar mais, novos preços" + print do pedido Magalu
"Aguardando Nota Fiscal": 2P SDD62C20/C25/C32/C40/C63 Qtd 5 R$ 99,50 cada linha; 1P SDD61C16/C25 Qtd 5 R$ 29,50 cada linha.

- Custo Magalu usado: 19,90 (2P) e 5,90 (1P) = valor da linha ÷ 5. SUPOSIÇÃO, não verificado: falta a NF.
  Gmail da loja (13/12): nenhum e-mail do pedido nem da nota (só boas-vindas e códigos de acesso).
- Custo do estoque atual (custo_oficial.json, NF Martins): 2P 32A 19,91 (NF 5832529, 5 un), 2P 40A 19,47 (4 un),
  2P 63A 19,90 (5 un); 1P 16A e 25A 6,99 (NF 3055276, 5 un cada). 2P 20A: nenhuma NF (Bling custo 0). 2P 25A: sem anúncio.
- Conta: refaz1212/calc.py (tarifa listing_prices e frete shipping_options/free pela API, 4% Simples, 0,65), lucro e % sobre a mercadoria.
- API ML 13/12 03:32 UTC. Oferta Natal P-MLB18407186: started 13/12 03:00Z até 24/12 03:00Z.

| Modelo | Anúncio | Preço hoje | Lucro hoje (NF Martins) | Lucro hoje com custo Magalu | Preço 5% (Magalu) | Preço 10% (Magalu) |
|---|---|---|---|---|---|---|
| 2P 20A | MLB8079285964 próprio | 54,89 | sem NF | 17,58 | 33,73 | 34,90 |
| 2P 25A | sem anúncio | - | - | - | - | - |
| 2P 32A | MLB5634653623 próprio | 33,63 | 1,00 (5,0%) | 1,01 (5,1%) | 33,61 | 34,79 |
| 2P 40A | MLB8079286000 próprio | 33,20 | 0,98 (5,0%) | 0,55 (2,8%) | 33,73 | 34,90 |
| 2P 63A | MLB5634676291 próprio | 33,61 | 1,00 (5,0%) | 1,00 (5,0%) | 33,61 | 34,79 |
| 1P 16A | MLB8072209102 próprio | 16,50 (Natal 16,09) | 0,35 / Natal 0,01 | 1,44 / Natal 1,10 | 15,15 | 15,50 |
| 1P 16A | MLB8129320764 catálogo | 17,09 (Natal 16,09) | 0,85 / Natal 0,01 | 1,94 / Natal 1,10 | 15,15 | 15,50 |
| 1P 25A | MLB8072209136 próprio | 16,50 (Natal 16,09) | 0,35 / Natal 0,01 | 1,44 / Natal 1,10 | 15,15 | 15,50 |
| 1P 25A | MLB5652764131 catálogo | 17,09 (Natal 16,09) | 0,85 / Natal 0,01 | 1,94 / Natal 1,10 | 15,15 | 15,50 |

- Catálogo: price_to_win 0,50 (16A) e 1,00 (25A), visit_share "minimum": valor absurdo, não seguir (regra da skill).
- 1P a 15,15 vendendo peça do lote Martins (6,99): prejuízo de cerca de 0,79 por unidade.
- Pausados (sem mudança): MLB5628303993 32A 37,99; MLB5628313525 40A 36,99; MLB5628313563 63A 37,99.
- Skill executada: marketplace-growth-intelligence (Skill tool, 13/12), com os números acima.

## Refeito com a base nova da margem (Paulo, 13/12/2026)
Regra: "A margem tem que ser sempre sobre a mercadoria + impostos + embalagem e etiqueta, taxas das plataformas não interessa".
Margem = lucro ÷ (mercadoria + imposto 4% + 0,65). Tarifa e frete do ML fora da base (frete como taxa da plataforma: leitura minha, a confirmar).
Script: simula2.py, resultado simula2.json, calculadora calc_1312.py (cópia de scratchpad/refaz1212/calc.py).

| Disjuntor | Anúncio | Preço hoje | Margem hoje (base nova) | Preço 5% | Preço 10% |
|---|---|---|---|---|---|
| 2P 20A | MLB8079285964 | 54,89 | sem NF | 33,85 (lucro 1,11) | 35,15 (2,20) |
| 2P 32A | MLB5634653623 | 33,63 | 4,6% (1,00) | 33,73 (1,10) | 35,03 (2,20) |
| 2P 40A | MLB8079286000 | 33,20 | 4,6% Martins (0,98) / 2,5% Magalu (0,55) | 33,31 Martins / 33,85 Magalu | 34,59 / 35,15 |
| 2P 63A | MLB5634676291 | 33,61 | 4,5% (1,00) | 33,73 (1,10) | 35,03 (2,20) |
| 1P 16A e 25A | MLB8072209102, MLB8072209136 | 16,50 (Natal 16,09) | hoje 4,2%; Natal 0,1% Martins / 15,2% Magalu | 16,58 Martins / 15,22 Magalu | 17,07 / 15,65 |
| 1P 16A e 25A catálogo | MLB8129320764, MLB5652764131 | 17,09 (Natal 16,09) | hoje 10,2%; Natal igual aos próprios | 16,58 / 15,22 | 17,07 / 15,65 |

## Decisões do Paulo (13/12/2026)
- "Deixe tudo com 5": 4 Steck 2P gravados a 5% na base nova (log ../log_steck_5pct_1312.json).
- "Deixe os monopolares na promoção de natal": 4 Steck 1P ficam a 16,09 no Natal, sem mudança.
- 108 anúncios da escala (comparacao_5pct_108_1312.xlsx): "Não existe diferença que justifique está mexida, deixa como está". Nada alterado.
