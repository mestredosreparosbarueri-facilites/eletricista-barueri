# O que não consegui verificar (F0, 20/12/2026)

1. **Páginas da documentação do ML.** developers.mercadolivre.com.br dá 403 para o agente de busca. Li a documentação pelo Context7, sem abrir as páginas diretamente.
2. **Limite geral de chamadas do ML.** Não achei. Existe só o exemplo do endpoint de Full (500 chamadas a cada 60 s) e nenhum cabeçalho de limite nas respostas.
3. **Quantos dos 304 anúncios ativos são de catálogo.** Esse número define quantas chamadas `price_to_win` serão feitas. Usei o teto de 304.
4. **Página máxima (limit) de `/users/{U}/items/search` e de `ads/search`.** Não testei limit=100.
5. **Endpoint de métricas por ad_group** (`/advertising/MLB/product_ads/campaigns/{id}/ad_groups/metrics`). Está na documentação como "current", mas não testei ao vivo.
6. **Até quando `ads/search` funciona.** A documentação diz que foi removido em 30/05/2026, mas respondeu 200 em 20/12/2026.
7. **CPU por invocação no Worker Free (10 ms).** Não medi. Vai ser medido na F1.
8. **Se `listing_prices` com `logistic_type` e `shipping_mode` muda a tarifa** em relação ao teste sem esses parâmetros. Não comparei.
9. **Dados do Pilar 1 sem fonte na API**: vendedores fortes no top 20, dono do catálogo, Full presente. A busca pública e `/products/{id}/items` dão 403.
