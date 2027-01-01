# Endpoints do Mercado Livre usados no mdr-intel-ml (F0)

Data da pesquisa e dos testes: 20/12/2026.
Conta testada: vendedor 3345968017. Anúncio de teste: MLB5634712157, categoria MLB30208.

## Fontes

- **Documentação oficial do ML.** O site developers.mercadolivre.com.br devolveu 403 para o agente de busca. Por isso a documentação foi lida pelo Context7 (biblioteca `/websites/developers_mercadolivre_br_pt_br`). Os links abaixo são as URLs de origem que o Context7 informa. Não abri essas páginas direto no navegador.
- **Teste ao vivo.** Cada endpoint foi chamado com GET usando o token da conta. As respostas brutas estão no scratchpad desta sessão (`f0/live_tests_2012.json` e `f0/live_tests_2012_b.json`). Esses arquivos não vão para o repositório porque têm dados da conta.

Regra do projeto: o código só pode usar endpoint e campo que estejam nesta lista. Se faltar algo, a fase para e pergunta ao Paulo.

## 1. Endpoints que funcionaram (GET → 200 em 20/12/2026)

| # | Endpoint | Documentação oficial | Campos vistos no teste | Pilar |
|---|---|---|---|---|
| 1 | `/items/{id}` | (não procurada no Context7; endpoint base de anúncio) | id, title, seller_id, category_id, price, status, listing_type_id, catalog_listing, shipping, attributes… | todos |
| 2 | `/users/{U}/items/search?status=active` | não procurada | seller_id, results (ids), paging | todos |
| 3 | `/items/{id}/visits/time_window?last=N&unit=day` | .../autenticacao-e-autorizacao/recurso-visits | item_id, date_from, date_to, total_visits, results[] | Orgânico |
| 4 | `/users/{U}/items_visits/time_window?last=N&unit=day` | .../recurso-visits | user_id, total_visits, results[date,total,visits_detail] (total da conta, não por anúncio) | Orgânico |
| 5 | `/item/{id}/performance` | .../qualidade-das-publicacoes (substitui /health) | score 0–100, level, calculated_at, buckets/variables/rules (status PENDING/COMPLETED) | Orgânico |
| 6 | `/items/{id}/price_to_win?siteId=MLB&version=v2` | .../concorrencia-em-catalogo | current_price, price_to_win, boosts, status, winner. Anúncio fora de catálogo: status `not_listed`, motivo `item_not_opted_in` | Catálogo |
| 7 | `/products/search?status=active&site_id=MLB&q=` | não procurada | keywords, paging, results, query_type | Catálogo |
| 8 | `/products/{id}` | .../concorrencia-em-catalogo | name, attributes (BRAND), status. **`buy_box_winner` veio null em 497 de 497 produtos (20/12)** | Catálogo |
| 9 | `/highlights/MLB/category/{cat}` | .../mais-vendidos-no-mercado-livre | query_data, content (até 20: id, position, type ITEM/PRODUCT/USER_PRODUCT) | Catálogo/Orgânico |
| 10 | `/trends/MLB/{cat}` e `/trends/MLB` | .../autenticacao-e-autorizacao/tendencias | lista de {keyword, url}: 42 na categoria testada e 50 no site | Orgânico |
| 11 | `/categories/{cat}` e `/categories/{cat}/attributes` | não procurada | 66 atributos na categoria testada | Orgânico |
| 12 | `/sites/MLB/domain_discovery/search?q=` | não procurada | domain_id, domain_name, category_id, category_name, attributes | Orgânico |
| 13 | `/sites/MLB/listing_prices?price&category_id&listing_type_id` | .../comissao-por-vender | sale_fee_amount, sale_fee_details (fixed_fee, percentage_fee, meli_percentage_fee). A doc pede também logistic_type e shipping_mode para o cálculo exato | margem |
| 14 | `/users/{U}/shipping_options/free?item_id=` | .../mercado-envios-custos-e-cotacoes | coverage.all_country.list_cost, billable_weight. A doc avisa: `list_cost` pode vir 0 sem contexto suficiente | margem |
| 15 | `/suggestions/user/{U}/items` | .../referencias-de-precos | lista de 210 anúncios com sugestão | Catálogo |
| 16 | `/suggestions/items/{id}/details` | .../referencias-de-precos | status (with_benchmark_highest/high, no_benchmark_ok/lowest), suggested_price, costs. **404 para anúncio sem sugestão** (MLB5634712157) e 200 para MLB8149990976 | Catálogo |
| 17 | `/orders/search?seller={U}&order.status=paid` e `&item={id}` | não procurada | results, paging, filters | todos |
| 18 | `/post-purchase/v1/claims/search` | .../gerenciar-reclamacoes | data[id, resource_id, status, type, stage, reason_id], paging. **Exige ao menos um filtro real.** Recomendado: `players.role=respondent&players.user_id={U}` | reputação |
| 19 | `/users/{U}?attributes=seller_reputation` | não procurada | level_id, real_level, protection_end_date, transactions. **Usar sempre com `attributes=`**: sem ele vem nome, CPF e endereço (dado pessoal, não gravar) | reputação |
| 20 | `/reviews/item/{id}` | não procurada | rating_average, stars, reviews, paging | Orgânico |
| 21 | `/advertising/MLB/advertisers/{adv}/product_ads/campaigns/search` (header `api-version: 2`) | .../product-ads-para-catalogo-e-user-products-leitura | paging, results. Métricas: cost, clicks, prints, acos, tacos, roas, direct/indirect/total_amount, units_quantity, advertising_items_quantity… `aggregation_type=DAILY` funcionou | Ads |
| 22 | `/advertising/MLB/advertisers/{adv}/product_ads/ads/search` (api-version 2) | mesma página: **marcado "deprecated, removido em 30/05/2026"** | respondeu 200 em 20/12/2026 (total 789). Risco: pode parar sem aviso. Substituto oficial: endpoint 23 | Ads |
| 23 | `/advertising/MLB/product_ads/campaigns/{camp}/ad_groups/metrics` | mesma página (marcado "current") | ad_group_id, metrics. Sem `filters[ad_group_ids]`, só aceita 1 dia (date_from = date_to). **Não testei ao vivo** | Ads |

Base das URLs de documentação: `https://developers.mercadolivre.com.br/pt_br/` + o caminho mostrado.

## 2. Endpoints que NÃO funcionam (bloqueados ou removidos)

| Endpoint | Resultado em 20/12/2026 | Impacto |
|---|---|---|
| `/sites/MLB/search` (busca pública) | 403 forbidden | Não dá para ler o top 20 da busca nem contar vendedores fortes, Full ou dono do catálogo pela busca |
| `/products/{id}/items` | 403 PolicyAgent | Não dá para listar todos os vendedores de um catálogo |
| `/items?ids=a,b` (multiget) | 403 "Resource deprecated" | Substituto oficial `/items/bulk?ids=` (até 20, `attributes=body.campo`) → 200 em 20/12, **só para anúncios nossos**; anúncio de outro vendedor volta 403 dentro do bulk |
| `/items/{id}` de outro vendedor | 403 access_denied | Não dá para ler preço/envio/vendedor de concorrente |
| `/user-products/{id}` de outro vendedor | 403 "caller is not allowed" | idem |
| `/visits/items?ids=a,b` | 400 (máximo 1 item) | Uma chamada por anúncio |
| `/items/{id}/health` e `/health/actions` | 404 | Usar `/item/{id}/performance` |
| `/marketplace/benchmarks/...` | 403 | Sem benchmark de categoria |

**Consequência para o Pilar 1 (Catálogo).** O "número de vendedores fortes no top 20", o "dono do catálogo" e o "Full presente" **não são coletáveis** pela API com este token. O que sobra:

- `buy_box_winner` de `/products/{id}`;
- o vencedor e os boosts do `price_to_win`, só para anúncios nossos que estão no catálogo;
- os 20 de `/highlights`.

Não tentar contornar com raspagem nem com verificação anti-robô (regra do Paulo).

## 3. Limite de chamadas (rate limit)

- Nenhuma resposta trouxe cabeçalho de limite (`X-RateLimit-*` ou `Retry-After`).
- A documentação só dá um exemplo, para o endpoint de reposição Full: 500 chamadas a cada 60 s por vendedor, HTTP 429 ao passar, e possível bloqueio temporário se a mesma chamada se repetir (fonte: .../planejamento-de-reposicao-para-fulfilment).
- **Não achei limite geral oficial.** O projeto vai tratar 429 com espera crescente e manter no máximo ~5 chamadas por segundo. Esse número é **estimativa**.

## 4. OAuth

Fonte: .../autenticacao-e-autorizacao.

- O access token dura 6 h (`expires_in` 21600).
- O refresh token é de uso único: cada renovação devolve um refresh novo, que precisa ser gravado na hora. Se a gravação falhar, a integração cai.
- É a única chamada não-GET permitida: `POST /oauth/token`.

## 5. Acréscimos de 20/12/2026 (F0 reaberta)

Ver `research/bloqueios.md` (corpos completos e escopos) e `docs/relatorio-dominio-nicho.md`. `/items/bulk?ids=` e `/users/bulk?ids=` documentados em .../autenticacao-e-autorizacao/itens-e-buscas (migração do multiget até 25/10/2026).
