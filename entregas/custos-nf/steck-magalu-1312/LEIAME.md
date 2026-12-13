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
