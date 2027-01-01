# Diagnóstico ML: skill marketplace-growth-intelligence (11/12/2026)

## Prova de execução

**Skill:** chamada com a ferramenta Skill.

**Arquivos lidos:** SKILL.md e as 8 referências:
- business-rules
- pareto-ioc
- catalog-competition
- seo-cro
- action-system
- data-model
- bundle-engine
- examples

As 4 planilhas modelo em templates/ também foram lidas.

**Dados:** API do ML, lida em 11/12 por volta das 19h UTC.

| Dado | Endpoint | Arquivo |
|---|---|---|
| Anúncios ativos (279), um a um | `/items/{id}` | items.json |
| Qualidade do anúncio | `/item/{id}/performance` | items.json |
| Visitas em 30 dias | `/items/{id}/visits/time_window` | items.json |
| Pedidos de 60 dias (74) | `/orders/search`, com `sale_fee` real | orders60.json |
| Frete real de cada pedido | `/shipments/{id}/costs` | orders60.json |
| Preço para ganhar (81 de catálogo) | `price_to_win` | catalogo_ptw.json |
| Tarifa no preço para ganhar | `/sites/MLB/listing_prices` | catalogo_ptw.json |
| Sugestões de preço do ML (201) | `/suggestions` | sugestoes_preco.json |

**Custos** (custos.json):
- **CONFIRMADO:** NF ou Paulo, vindos da tabela_formula_v3 (custo total do kit), custo_por_anuncio e custo_por_sku. Tekbond a 7,03/un, confirmado pelo Paulo.
- **PROVISÓRIO:** FluxoPro, ou o custo informado nos dados fiscais do ML.
- **AUSENTE:** 43 anúncios.

**Etapas:**
- A, B e C: analise.py, com saída em saida_analise.txt.
- A2 (catálogo): final.py, com saída em saida_catalogo.txt.
- D (Pareto): analise.py.
- E, F e G: este relatório.

## Achados principais

1. **"91 anúncios para melhorar"** são os 92 anúncios com nível "medium" no `/item/performance`. Eles têm em média 5 pendências cada, e o que o ML pede neles é:
   - promoção: 92 anúncios;
   - vídeo (clips): 91;
   - Premium: 90;
   - frete grátis: 83;
   - preço de atacado: 79;
   - características: 27;
   - Anatel: 15;
   - estoque: 10;
   - catálogo: 9;
   - fotos: 2.

   Só 2 desses anúncios pedem foto. 88 dos 92 não venderam em 60 dias.
2. **Fotos.**
   - Dos 75 anúncios próprios de ontem, 71 estão com 6 fotos ou mais e 4 estão com 5.
   - 52 anúncios com menos de 6 fotos são de catálogo, onde a foto vem do ML.
   - Os próprios com menos de 6 fotos são 21:
     - 14 são kits criados em 11/12, com 5 slides;
     - 4 são da lista de ontem (com 5 fotos);
     - 3 não estavam na lista de ontem.
3. **"84 preços para gerenciar":** a API trouxe 201 anúncios com sugestão de preço, 126 delas aplicáveis. Todas as 126 baixam o preço. No preço sugerido, só 1 fica com margem de 10% ou mais, e 80 não têm custo para conferir. Seguir as sugestões dá prejuízo.
4. **Energia × Retorno (30 dias):**
   - **Catálogo:** 81 anúncios, 1.245 visitas, 90 unidades, R$ 2.218,88 de receita e MC de R$ 32,30.
   - **Próprio:** 198 anúncios, 304 visitas, 8 unidades, R$ 224,92 de receita e MC de R$ 15,90.
   - Sem visita: 124 anúncios ativos. Sem venda em 60 dias: 263 anúncios ativos.
5. **Frete come a margem:** no painel 12W foram 53 unidades e R$ 830,91 de receita em 60 dias, com R$ 161,35 de frete e MC de −R$ 11,01 (−1,3%).
6. **Custo errado no ML:** o SKU "1" (painel 12W) tem custo R$ 19,90 nos dados fiscais do ML, mas a NF de 21/08 diz R$ 10,30.

## Sinaleiro, Pareto, catálogo e IOC

Os números estão em sinaleiro60.json, saida_analise.txt e catalogo_ptw.json.

**Sinaleiro:** o frete é o real de cada pedido. Em pedido de carrinho, o frete foi rateado pelo valor de cada item; esse rateio não foi conferido.

**Pareto 60 dias:**
- 12 de 33 anúncios vendidos fazem 80% da receita, ou seja, 4,3% dos 279 ativos.
- Na contribuição, 2 anúncios fazem 80% da MC conhecida.

**Catálogo:** 57 anúncios estão perdendo (competing). Só 3 mantêm 10% ou mais de margem no preço para ganhar:
- Kit 3 Cola Tekbond: 18%;
- Unipega 007: 22,1%;
- Steck mono: 10,1%.

Nos anúncios em que o preço para ganhar fica abaixo do custo, o número é suspeito e não deve ser seguido.

**IOC:** PARCIAL. Faltam tendência, publicidade e prazo de reposição. Não dei notas inventadas.

## Plano de ação (etapa G), 11/12, sem nada executado

Arquivos: plano2.py, tiers.py e plano_precos.json.

O frete usado é o real dos pedidos de 1 unidade. As promoções foram lidas em `/items/{id}/prices`.

1. **Painel 12W (MLB7790693568)**
   - Preço cheio R$ 29,76, mas está numa promoção ativa a **R$ 18,68**.
   - Nas 7 vendas de 1 unidade, o frete foi de 5,95 a 6,95. A R$ 18,68 dá cerca de **−6%**. A R$ 29,76 daria **27,7%**.
   - Em 2 pedidos grandes (26 e 20 unidades), a unidade saiu a 15,74 e 14,43.
   - **Proposta:** sair da promoção ou subir a promoção para **R$ 22,68 (10%)** ou **R$ 26,20 (20%)**, conferido na API.
2. **Jogo Broca Widia (MLB5551044139):** R$ 41,99, com frete de 12,95 por pedido simples. Margem de **−2,9%**. Preço de 10% = **R$ 49,32**; de 20% = **R$ 57,03**. O custo de 22,90 é PROVISÓRIO.
3. **Alicate EDA 6" (MLB7859928622):** promoção a R$ 20,89, com frete de 6,85 por unidade. Margem de cerca de **−1,7%**.
4. **Spot 6W (MLB7796737748):** 4 unidades vendidas a 12,51, com frete de 23,80. Deu prejuízo.
5. **Kit 3 Cola Tekbond (MLB7984386916):** baixar de 44,55 para **43,00** (o preço para ganhar). A margem fica perto de 18% com frete estimado de 6,85. É o único do catálogo que vale disputar.
6. **Dados fiscais do SKU "1":** custo cadastrado de **19,90**, mas a NF diz **10,30**. Corrigir.
7. **Sugestões de preço do ML e preço de atacado:** não aceitar.
   - As 126 sugestões baixam o preço e só 1 mantém 10% de margem.
   - O atacado é pedido em 79 anúncios, mas os pedidos grandes do painel saíram com margem baixa.
