# Relatório de Ads e da conta — Mercado Livre MDR — fechamento 23/12/2026 23:59

Só leitura. Nada foi pausado, alterado, aceito ou rejeitado.

**Fontes (lidas em 24/12, às 05:30–06:00 de Brasília):**
- API de Ads do ML: `/advertising/MLB/advertisers/3592855/product_ads/campaigns/search` e `/ads/search`, com métricas e resumo. Cobre 35 campanhas e 841 anúncios.
- API de itens do ML: `/items/{id}`, `/items/{id}/visits/time_window` e `/items/{id}/price_to_win`.
- AdMan: `get_account_metrics` (custId 3345968017), `get_agents` e `get_agent_alerts`.
- Margem sem Ads de cada item: arquivo `viab/decisao3.json`, que segue a fórmula do Paulo com o custo da NF. Ela não foi relida hoje.

**Períodos:**
- "Dia": 23/12.
- "Mês": de 01/12 a 23/12.
- As visitas são dos últimos 23 dias até 23/12.

## 1. Conta geral

| Métrica | Dia 23/12 | Mês (01–23/12) | Fonte |
|---|---|---|---|
| Faturamento total | R$ 1.052,52 (26 un.) | R$ 7.488,46 (232 un.) | AdMan |
| Gasto em Ads | R$ 7,21 | R$ 372,46 | API Ads |
| Vendido via Ads | R$ 66,55 (3 un.) | R$ 2.120,35 (50 un.: 44 diretas e 6 indiretas) | API Ads |
| Vendas orgânicas dos anúncios em Ads | 18 un. / R$ 741,00 | 113 un. / R$ 3.330,00 | API Ads |
| ROAS | 9,23 | 5,69 | API Ads |
| ACOS | 10,83% | 17,57% | API Ads |
| TACOS (gasto em Ads ÷ faturamento total) | 0,69% | 4,97% | conta |
| Cliques / impressões | 25 / 6.556 | 675 / 302.814 | API Ads |
| Impressões perdidas por ranking | — | 93,4% | AdMan |
| Impressões perdidas por orçamento | — | 0% | AdMan |

**Leitura:**
- O ACOS do mês está em 17,6%, acima da meta de 10%.
- O TACOS está em 4,97%, dentro do teto de 5%.
- Não falta orçamento: a perda por orçamento é 0%. A perda é por ranking, 93,4%. Pôr mais dinheiro sozinho não resolve. O que destrava é o ROAS-alvo, o preço e o catálogo.

## 2. Por campanha (mês; só as que gastaram ou estão ativas)

| Campanha | Status | Orç./dia | Gasto mês | Cliques | Vendas Ads | Vendido | ROAS | ACOS | TACOS da campanha* |
|---|---|---|---|---|---|---|---|---|---|
| Campanha Mercado Livre | **pausada** | 50 | **224,03 (60% do gasto)** | 389 | 37 | 1.260,15 | 5,62 | 17,78% | 5,2% |
| MDR2 | ativa | 50 | 82,50 | 128 | 6 | 652,80 | 7,91 | 12,64% | 12,6% |
| MDR11 Mat. Elétricos 3 | ativa | 25 | 39,67 | 80 | 1 | 39,34 | **0,99** | **100,8%** | 24,6% |
| MDR17 Mat. Elétricos 9 | ativa | 25 | 5,63 | 15 | 0 | 0 | 0 | — | — |
| MDR3 | ativa | 50 | 5,09 | 19 | 1 | 33,20 | 6,52 | 15,3% | 7,8% |
| MDR6 Ferram. Manuais 2 | ativa | 25 | 3,22 | 10 | 4 | 111,87 | **34,74** | **2,88%** | 2,9% |
| MDR5 Ferram. Manuais 1 | ativa | 25 | 2,75 | 11 | 0 | 0 | 0 | — | — |
| MDR24 Iluminação 5 | ativa | 25 | 2,61 | 6 | 1 | 22,99 | 8,81 | 11,35% | 11,4% |
| MDR32 Kits Mala Emtop | ativa | 100 | 2,57 | 2 | 0 | 0 | 0 | — | — |
| MDR13, 23, 25, 16, 33, 19, 9, 18, 15 | ativas | 25–50 | 0,06 a 1,94 cada | 1–5 | 0 | 0 | — | — | — |
| MDR34 e MDR35 (criadas em 23–24/12) | ativas | 50 | 0,00 | 0 | 0 | 0 | — | — | — |
| MDR4, 7, 8, 10, 12, 14, 20, 26, 27–31 | ativas | 25–50 | 0,00 | 0 | 0 | 0 | — | — | — |

\* TACOS da campanha = gasto ÷ (vendido via Ads + vendas orgânicas dos seus anúncios), pela API de Ads.

**Notas:**
- No dia 23/12 a campanha que mais vendeu foi a MDR6: R$ 0,97 de gasto e 2 vendas.
- Os anúncios da MDR33 gastaram no mês, mas o gasto ficou na campanha em que estavam antes. A tabela da parte 3 é por anúncio e soma o mês todo.

## 3. Por produto (os anúncios que gastaram ou venderam pelo Ads no mês; 52 no total, os principais abaixo)

| Anúncio | Produto | Preço | Est. | Catálogo | Ads agora | Gasto | Visitas | Vendas Ads | Vendido Ads | ACOS | Orgân. | Margem s/ Ads |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MLB8192678910 | Furadeira parafusadeira 48V | 389,00 | **0 (pausado)** | não | hold | 81,04 | 135 | 6 | 652,80 | 12,4% | 0 | DADO AUSENTE |
| MLB7984362000 | Kit 10 Tekbond | 132,64 | 150 | disputando (ganha a 118,00) | pausado | 44,22 | 40 | **0** | 0 | — | 4 | DADO AUSENTE |
| MLB5712195953 | Extensão 30 m (próprio) | 78,99 | 6 | não | hold | 44,19 | 75 | 2 | 113,48 | **38,9%** | 1 | DADO AUSENTE |
| MLB5634653587 | Steck 2P 16A | 41,95 | 298 | não | **ativo MDR33** | 41,18 | 96 | 4 | 147,71 | **27,9%** | 0 | 36,1% |
| MLB5695040667 | Steck 2P 63A SDD62C63 | 39,89 | 2 | **ganhando** | **ativo MDR11** | 24,20 | 112 | 1 | 39,34 | **61,5%** | 4 | 27,4% |
| MLB7984386916 | Kit 3 Tekbond | 43,10 | 500 | disputando (ganha a 42,42) | ativo | 23,94 | 57 | 2 | 87,38 | 27,4% | 1 | 35,9% |
| MLB5634712157 | Steck 2P 10A | 48,35 | 298 | não | ativo MDR33 | 17,53 | 65 | **8** | 214,59 | **8,2%** | 0 | 35,1% |
| MLB7859928622 | Alicate diagonal Excellent | 26,08 | 27 | disputando (ganha a 17,11) | pausado | 15,96 | 106 | 3 | 64,75 | 24,7% | 10 | DADO AUSENTE |
| MLB8079286006 | Steck 2P 50A | 69,99 | 291 | não | ativo MDR33 | 11,51 | 58 | 0 | 0 | — | 9 | 154,2% (conferir) |
| MLB5679175493 | Kit 3 Tekbond (catálogo) | 43,10 | 498 | **ganhando** | ativo | 9,81 | 26 | 2 | 86,20 | 11,4% | 0 | 35,9% |
| MLB8079286000 | Steck 2P 40A | 43,41 | 5 | não | ativo MDR33 | 9,31 | 44 | **0** | 0 | — | 0 | 45,5% |
| MLB8079285964 | Steck 2P 20A | 43,41 | 5 | não | ativo MDR33 | 5,82 | 43 | 2 | 67,59 | 8,6% | 0 | 24,8% |
| MLB8139499166 | Kit interruptor duplo + tomada | 56,99 | 5 | não | ativo MDR33 | 4,59 | 15 | 0 | 0 | — | 0 | 75,8% |
| MLB7790693568 | Painel LED 12W sobrepor | 23,74 | 941 | disputando (ganha a 21,51) | ativo MDR24 | 2,81 | **574** | 1 | 22,99 | 12,2% | **58** | **1,8%** |
| MLB7991620812 | Alicate diagonal Emtop 6" | 35,99 | 10 | não | **fora de campanha** | 2,39 | 48 | **4** | 134,14 | **1,8%** | 3 | DADO AUSENTE |
| MLB5634676291 | Steck 2P 63A | 43,41 | 5 (anúncio pausado) | não | hold | 2,24 | 29 | **8** | 280,18 | **0,8%** | 3 | DADO AUSENTE |
| MLB8150653744 | Detector de tensão Starfer | 45,48 | 59 | não | ativo MDR6 | 1,66 | 5 | 1 | 45,48 | 3,7% | 0 | 35,7% |
| MLB8027075746 | Chave Phillips Sata | 23,57 | 3 | 1º lugar dividido | ativo MDR6 | 1,43 | 7 | 2 | 46,40 | 3,1% | 0 | 44,9% |
| MLB8027088716 | Chave Torx Eda | 19,99 | 2 | 1º lugar dividido | ativo MDR6 | 0,13 | 3 | 1 | 19,99 | 0,7% | 0 | 50,7% |

As 52 linhas completas estão em `/tmp/claude-0/s/387704906097/scratchpad/rel24/anal.json`.

## 4. Linha vermelha: gastou e não converteu, ou o Ads come o lucro → proposta de PAUSA no Ads

| Anúncio | Por quê (números) | Proposta |
|---|---|---|
| [MLB5695040667 Steck 2P 63A](https://produto.mercadolivre.com.br/MLB-5695040667-disjuntor-din-63a-bifasico-curva-c-steck-sdd62c63-_JM) | R$ 24,20 de Ads, 112 visitas, 1 venda (ACOS 61,5%). **Ganha o catálogo** e teve 4 vendas orgânicas. A MDR11 inteira dá ROAS 0,99. | Tirar do Ads e deixar só no catálogo: o mesmo caso da extensão de 30 m. |
| [MLB7790693568 Painel LED 12W](https://produto.mercadolivre.com.br/MLB-7790693568-painel-led-de-sobrepor-quadrado-12w-branco-frio-para-teto-127220v-_JM) | A margem sem Ads é 1,8% (Sinaleiro vermelho). Qualquer real de Ads dá prejuízo. Vende sozinho: 58 orgânicas e 574 visitas. | Tirar do Ads. |
| [MLB5634653587 Steck 2P 16A](https://produto.mercadolivre.com.br/MLB-5634653587-disjuntor-bipolar-steck-curva-c-3ka-trilho-din-6a-a-63a-16a-_JM) | R$ 41,18 em 4 vendas: R$ 10,30 de Ads por venda (ACOS 27,9%, quase 3 vezes a meta de 10%). | Pausar no Ads ou subir o ROAS-alvo. |
| [MLB8079286000 Steck 2P 40A](https://produto.mercadolivre.com.br/MLB-8079286000-disjuntor-bipolar-steck-curva-c-3ka-trilho-din-6a-a-63a-40a-_JM) | R$ 9,31, 44 visitas e 0 vendas, com estoque 5. | Pausar no Ads. |
| [MLB8079286006 Steck 2P 50A](https://produto.mercadolivre.com.br/MLB-8079286006-disjuntor-bipolar-steck-curva-c-3ka-trilho-din-6a-a-63a-50a-_JM) | R$ 11,51, 58 visitas e 0 vendas pelo Ads, mas 9 orgânicas. A margem de 154% no arquivo precisa ser conferida. | Pausar no Ads: vende sem ele. |
| MLB7984362000 Kit 10 Tekbond | R$ 44,22, 40 visitas e 0 vendas pelo Ads. | Já está pausado no Ads. Manter assim. |
| Campanha MDR11 | R$ 39,67 em 1 venda (ROAS 0,99). | Revisar os itens; o principal é o 63A acima. |

## 5. Escala: converte bem com ACOS baixo → proposta de ESCALA

| Item ou campanha | Números | Proposta |
|---|---|---|
| **MDR6 Ferramentas Manuais 2** | ROAS 34,7, ACOS 2,9% e 4 vendas. Usa só 3% do orçamento e perde 97% das impressões por ranking (AdMan). | Baixar o ROAS-alvo de 10 para 9,5, como o agente LISAR propõe, ou para 7, que é mais agressivo. |
| [MLB7991620812 Alicate diagonal Emtop](https://produto.mercadolivre.com.br/MLB-7991620812-alicate-de-corte-diagonal-emtop-6-isolado-1000v-vermelho-azul-_JM) | 4 vendas com R$ 2,39 de Ads (ACOS 1,8%). Hoje está **fora de qualquer campanha**. | Colocar numa campanha: a MDR35 tem 4 vagas. |
| [MLB5634712157 Steck 2P 10A](https://produto.mercadolivre.com.br/MLB-5634712157-disjuntor-bipolar-steck-curva-c-3ka-trilho-din-6a-a-63a-10a-_JM) | 8 vendas, ACOS 8,2% e margem sem Ads 35,1%. | Manter e dar mais alcance. |
| MLB5634676291 Steck 2P 63A | 8 vendas com ACOS 0,8%. O **anúncio está pausado** com estoque 5. | Conferir por que está pausado; se puder vender, reativar. |
| MLB8192678910 Furadeira 48V | 6 vendas, R$ 652,80, ACOS 12,4%. **Estoque 0.** | Reposição: decisão de compra do Paulo. |
| MLB8150653744, MLB8027075746, MLB8027088716 (MDR6) | ACOS de 0,7% a 3,7%. | Escalam junto com a MDR6. |

## 6. Catálogo × Ads

**A extensão de 30 m confirma o exemplo do Paulo, pela API:**
- O anúncio próprio MLB5712195953 gastou R$ 44,19 no mês, com ACOS 38,9%, e está em hold.
- O de catálogo MLB5760678159 tem 14 vendas acumuladas, contra 3 do próprio.
- Os dois estão com estoque 6 agora (API, 24/12).

**Devem sair do Ads e ficar no catálogo:** MLB5695040667 (ganhando, ACOS 61,5%) e MLB7790693568 (margem 1,8%).

**Fora do catálogo, mas com chance de ganhar:**
- MLB7984386916 Kit 3 Tekbond: ganha a R$ 42,42, contra 43,10 hoje (−0,68). A margem de 35,9% suporta a diferença.
- MLB7984362000 Kit 10 Tekbond: ganha a 118,00, contra 132,64. DADO AUSENTE: margem nesse preço.
- O sifão MLB7985509164 (ganha a 19,68 contra 34,99) e o alicate MLB7859928622 (ganha a 17,11 contra 26,08) têm preço para ganhar muito abaixo do atual. Pela regra da skill, isso é suspeito e precisa ser conferido. Não recomendo disputar.

## 7. Agentes do AdMan (6 agentes, todos em modo MANUAL)

| Agente | Pendentes | O que pede | Cabível? |
|---|---|---|---|
| Otimizador de margem (15652) | 144 | Pausar no Ads os anúncios com participação de Ads abaixo de 10% e margem abaixo de 1%. | **Em bloco, não.** Na primeira página (50 alertas), quase todos têm gasto R$ 0,00: pausar não economiza nada e tira exposição. Só vale onde há gasto e margem negativa, por exemplo o sifão Luconi (R$ 2,49 de gasto e margem −1,31%). |
| Estoque – Pausa (15653) | 22 | Pausar no Ads os anúncios com estoque abaixo de 3. | **Em parte.** Só o SDD62C63 tem gasto real: R$ 23,43, ACOS 59,6% (= MLB5695040667). Esse é cabível. Os outros 21 têm gasto de 0 a 0,15. |
| Visibilidade LISAR (15654) | 1 | MDR6: ROAS-alvo de 10 para 9,5. | **Sim.** ROAS 30,4, ACOS 3,3% e 97% de perda por ranking. |
| Recupera oportunidades (15656) | 1 | Reativar o Ads do amperímetro Foxlux. | **Não.** ACOS 10,5%, mas margem de −21,3% segundo o AdMan: vende com prejuízo. Primeiro corrigir o preço. |
| Acelera o giro (15657) | 1 | Steck 1P 10A MLB8072209474 na promoção "Férias de Final de Ano" a R$ 14,43 (−28,9%). | **Não.** A margem atual já é 5,87% (AdMan). Com 28,9% de desconto fica negativa. |
| Evita desperdício (15655) | 0 | — | — |

## 8. Prévia do mês (01 a 23/12)

| Item | Valor | Fonte |
|---|---|---|
| Faturamento | R$ 7.488,46 (232 un., ticket médio R$ 31,12) | AdMan |
| Custos totais (produto, tarifas, frete, impostos e Ads somados pelo AdMan) | R$ 6.673,20 | AdMan |
| Gasto em Ads | R$ 372,46 | API Ads |
| **Margem de contribuição da MDR** | **R$ 476,85 = 6,6%** | AdMan |
| Divisão dos custos (produto, tarifa, frete, 4% de imposto) | DADO AUSENTE: o AdMan devolve só o total | — |
| **Projeção até 31/12** (ritmo linear de 23 dias; é projeção, não dado) | Faturamento ≈ R$ 10.093 e margem ≈ R$ 643 | conta |

**Atenção:**
- Pelo AdMan, o dia 23/12 sozinho deu margem de R$ 581,79 (55,3%), acima da margem do mês inteiro. Isso não fecha. Suposição, não verificado: os custos dos pedidos mais recentes ainda não foram lançados no AdMan.
- A margem real de 23/12 fica como DADO AUSENTE.
- Com 6,6% no mês, a conta como um todo está no **vermelho do Sinaleiro** (abaixo de 10%).
