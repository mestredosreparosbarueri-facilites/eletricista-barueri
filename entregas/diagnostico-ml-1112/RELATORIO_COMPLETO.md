# Diagnóstico completo — Mercado Livre (seller 3345968017) — 11/12/2026
Skill executada: `marketplace-growth-intelligence` (protocolo A, A2, B, C, D, E, F, G + formato de 9 seções).
Período: vendas 60 dias (pedidos até 11/12), visitas 30 dias. Fonte: API do ML; custos FluxoPro/tabelas; nada foi alterado no ML.

## Prova de cada etapa
| Etapa da skill | O que foi feito | Arquivo de prova |
|---|---|---|
| A | 279 anúncios ativos lidos 1 a 1; 74 pedidos/60d | items.json, orders60.json, linhas60.json |
| A2 | Catálogo × próprio, visitas, ptw, vencedor, **páginas parecidas (/products/search) nos 81 de catálogo** | saida_analise.txt, catalogo_ptw.json, provas/completa.json |
| B | Custo CONFIRMADO/PROVISÓRIO/AUSENTE + divergências | custos.json, provas/kits_play.json |
| C | Sinaleiro dos 279 no **preço efetivo** (promoção incluída), tarifa da API, **frete list_cost da API** por anúncio; variações | provas/completa.json |
| D | Pareto faturamento / contribuição / unidades | saida_analise.txt, sinaleiro60.json |
| E | Estoque ML × FluxoPro, cobertura, parado, ruptura | provas/estoque.json |
| F | IOC parcial com rubrica e travas | provas/ioc.json |
| Kits | Bundle Engine, frete por dimensão/peso pela API | provas/bundle.json |
| G | Fichas + plano hoje/7/30 dias | este arquivo |

## 1. Decisão executiva
1. **Promoções estão vendendo no prejuízo.** Painel 12W (53 un/60d, o campeão) vende a 18,68 com margem **−11,3%**. Alicate EDA a 20,89: **−1,7%**.
2. **Os 40 kits de painel Blumenau (PLAY) estão todos VERMELHOS** (−5,9% a 8,2%, custo provisório), 24 visitas e 0 venda em 30 dias.
3. **Sinaleiro geral (279 anúncios, preço efetivo):** VERMELHO 82, LARANJA 70, AMARELO 36, VERDE 48, sem custo 43.
4. O ML pede promoção/frete grátis/premium nos 92 "para melhorar". Pelo Sinaleiro **não dá para aceitar** sem antes ter margem.

## 2. Energia × Retorno (30 dias)
| Grupo | Anúncios | Visitas | Unid. | Receita | MC R$ |
|---|---|---|---|---|---|
| Catálogo | 81 | 1.245 | 90 | 2.218,88 | 32,30 |
| Próprio | 198 | 304 | 8 | 224,92 | 15,90 |
| Total | 279 | 1.549 | 98 | 2.443,80 | 48,20 |
- 124 anúncios sem nenhuma visita: foto/descrição não resolve isso.
- Catálogo: 57 perdendo, 21 ganhando, 2 empatados, 1 fora. Só **3** disputáveis com ≥10% no preço para ganhar: Kit 3 Cola (ptw 43 → 18,0%), Unipega (28,7%), Steck monopolar (16,7%, custo provisório).
- 14 preços para ganhar **abaixo do nosso custo** (ex.: interruptor 0,93; painel 5,83): marcados SUSPEITOS, não seguir.
- **Páginas de catálogo parecidas** (entre os 50 primeiros resultados de /products/search, mesmo domínio, ≥70% das palavras): 1 página em 19 produtos; 10 ou mais em 25 produtos; máximo 43 (estilete), 42 (painel 24W). Limite: a busca devolve só 50 por consulta.

## 3. Qualidade dos dados
- Custo: CONFIRMADO 109 · PROVISÓRIO 127 · AUSENTE 43.
- **Kits PLAY:** custo unitário da tabela Blumenau v3; o próprio FluxoPro escreve "Custo = suposição". Painel 12W 3000K: tabela 12,24 × FluxoPro 10,30 (divergente).
- Painel 12W: custo fiscal no ML 19,90 × NF 21/08 10,30.
- Estoque: FluxoPro sem SKU em 209 dos 279 SKUs → comparação impossível nesses (DADO AUSENTE). Estoques "redondos" no ML (1000: 15 anúncios; 300: 18) = valor de cadastro, **não conferido fisicamente**.
- Frete: usei o list_cost da API por anúncio. Nos pedidos reais o frete às vezes é maior (broca: 12,95 no pedido × 6,85 na API) → margem da broca **11,6% pela API, −2,9% pelo pedido real**.
- Variações: **0 dos 279 anúncios têm variação** (campo variations vazio em todos) → Sinaleiro por variação = por anúncio.
- Publicidade, devoluções e prazo de reposição: DADO AUSENTE.

## 4. Sinaleiro (fórmula: P − custo − 4%P − tarifa API − frete API − 0,65)
| Anúncio | Preço efetivo | Custo (status) | Tarifa | Frete | Margem | Cor | Preço p/10% | p/20% |
|---|---|---|---|---|---|---|---|---|
| Painel 12W MLB7790693568 (promo) | 18,68 | 10,30 (CONF.) | 2,15 | 6,95 | −11,3% | VERMELHO | 24,50 | 28,00 |
| Alicate EDA 6" MLB7859928622 (promo) | 20,89 | 10,40 (CONF.) | 2,51 | 6,85 | −1,7% | VERMELHO | 24,50 | 28,00 |
| Broca Widia MLB5551044139 | 41,99 | 22,90 (PROV.) | 5,04 | 6,85 | 11,6% | LARANJA | — | — |
| Kit 3 Cola MLB7984386916 (promo) | 43,69 | 21,09 (CONF.) | 5,02 | 6,85 | 19,1% | AMARELO | — | — |
| Spot 6W MLB7796737748 | 20,25 | 6,20 (CONF.) | 2,33 | 6,95 | 16,3% | AMARELO | — | — |
| Amperímetro MLB7797123272 | 71,99 | 39,90 (CONF.) | 8,64 | 8,25 | 16,2% | AMARELO | — | — |
| 40 kits PLAY | 65,99–366,99 | n×custo tabela (PROV.) | API | 9,15–27,05 | −5,9% a 8,2% | VERMELHO (40) | — | — |
Tabela completa dos 279: provas/completa.json (campos pct, fee, frete_list, preco_efetivo).

## 5. Pareto (60 dias)
- Faturamento: R$ 3.623,91; **12 de 33 anúncios vendidos (4,3% dos 279 ativos) = 80%**.
- Unidades: 145; 12 anúncios = 80%.
- Contribuição: só 8 anúncios têm custo e venda; 2 fazem 80% de R$ 151,03. R$ 1.179,11 de receita sem custo → contribuição INCOMPLETA.
- Painel 12W sozinho: 53 un, R$ 830,91 e margem negativa → é o maior atrator e o maior dreno.

## 6. IOC (parcial — rubrica da skill)
Medidas: margem 25, demanda 20, tendência 15 (só com ≥3 un), competição 15, estoque 10. **Ausentes:** kit/cross-sell 10 e esforço 5 (sem dado, não pontuei). Máximo possível = 85 (70 quando tendência não se aplica).
| IOC | Sinaleiro | Unid 60d | Anúncio | Trava |
|---|---|---|---|---|
| 62/85 | AMARELO 16,0% | 4 | Tekbond Kit 10 colas | melhorar preço/mix |
| 57/85 | AMARELO 19,1% | 4 | Kit 3 Cola | melhorar preço/mix |
| 50/85 | AMARELO 16,3% | 4 | Spot 6W redondo | melhorar preço/mix |
| 50/85 | VERMELHO −1,7% | 12 | Alicate EDA 6" | sem escala: corrigir preço |
| 50/70 | VERDE 32,0% | 2 | Disjuntor bipolar Steck | avaliar escala |
| 43/85 | VERMELHO −11,3% | 53 | Painel 12W | sem escala: corrigir preço |
| 43/85 | LARANJA 11,6% | 8 | Broca Widia | proteger margem |
Lista dos 279: provas/ioc.json.

## 7. Kits (Bundle Engine) — 2 propostas com evidência (a 3ª não tem evidência: só 1 compra conjunta em 69 pacotes)
**K1 — Painel 12W 6500K kit 10 (anúncio já existe: MLB5644165119)**
- Evidência: compradores levaram **20 e 26 painéis** num pedido só (orders60.json).
- Custo: 10 × 10,30 = 103,00 (NF 21/08; mesmo modelo = suposição, não conferido → PROVISÓRIO). Frete API 21,65. Categoria MLB189195.
- Hoje 149,99 → margem **1,0%** (VERMELHO). Para 10%: **168,50**. Para 20%: **194,50**. Comprado separado (10 × 29,76): 297,60.
- Teste: 14 dias a 168,50; sucesso = ≥2 vendas com margem ≥10%.

**K2 — Spot 6W redondo kit 6 (novo)**
- Evidência: compra de 4 spots num pedido; 4 un/60d; ambiente usa vários spots.
- Custo: 6 × 6,20 = 37,20 (CONFIRMADO). Pacote 18×9×12 cm, 1.962 g (6 × 327 g do cadastro; caixa = suposição).
- Frete API: 8,75 até R$ 75; **a partir de R$ 80 sobe para 15,05**.
- Margem: 65 → 12,8% · 70 → 17,9% · **75 → 22,4% (VERDE)**. Separado (6 × 20,25): 121,50.
- Teste: 14 dias a 75,00, estoque limitado a 5 kits; sucesso = ≥2 vendas.

## 8. Plano de ação (nada executado — tudo depende do seu "sim")
| Prazo | Ação | Anúncio | Evidência | Impacto (premissa) | Confiança | Esforço | Risco | Métrica |
|---|---|---|---|---|---|---|---|---|
| Hoje | Tirar promoção do painel 12W e pôr 24,50 (10%) ou 28,00 (20%) | MLB7790693568 / MLB5372144435 | −11,3% em 53 un/60d | de −2,11/un para +2,80 a +5,76/un | alta | baixo | vender menos | margem ≥10% e vendas/7d |
| Hoje | Alicate EDA: sair da promoção, 24,50 ou 28,00 | MLB7859928622 / MLB5438193709 | −1,7% em 12 un | +2,68 a +5,62/un | alta | baixo | perder buybox | idem |
| Hoje | Não aceitar promoções/preço de atacado/frete grátis do painel "para melhorar" | 92 anúncios | 88 sem venda; aceitar baixa a margem | evita prejuízo | alta | zero | nota de qualidade fica "medium" | — |
| 7 dias | Repreçar os 40 kits PLAY após confirmar custo real (NF) | kits_play.json | 40 vermelhos | — | baixa (custo suposição) | médio | — | margem ≥10% |
| 7 dias | Corrigir custo fiscal do SKU "1" para 10,30 | MLB7790693568 | 19,90 × NF 10,30 | dado correto | alta | baixo | — | — |
| 7 dias | Testar K1 a 168,50 e K2 a 75,00 | MLB5644165119 / novo | pedidos de 20 e 26 un | ver seção 7 | média | baixo | sem venda | ≥2 vendas/14d |
| 7 dias | Disputar Kit 3 Cola a 43 (18%) | MLB7984386916 | ptw 43, 43 visitas | ganhar vitrine | média | baixo | baixo | posição + vendas |
| 30 dias | Pôr SKU no FluxoPro nos 209 sem SKU e conferir estoque físico dos "300/1000" | todos | 209 sem SKU | Sinaleiro e estoque confiáveis | alta | alto | — | 100% casado |
| 30 dias | Revisar os 124 anúncios sem visita (pausar/juntar) | lista em items.json | 0 visitas/30d | menos energia gasta | média | médio | — | visitas |

## 9. Pendências (3 perguntas)
1. O painel 12W de MLB5644165119 (kit 10) é o mesmo modelo da NF 21/08 a 10,30?
2. Qual é o custo real (NF) dos painéis Blumenau Play 18W e 24W?
3. Aprova tirar a promoção e repreçar o painel 12W e o alicate EDA (24,50 ou 28,00)?
