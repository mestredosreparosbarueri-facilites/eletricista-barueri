# Exemplos de comportamento esperado

## Exemplo 1 — Produto verde sem giro
Entrada: SKU X, margem calculada de 23%, nenhuma venda no período, custo confirmado.
Resposta correta: classificar Verde, mas não recomendar compra de estoque. Propor teste de demanda com exposição limitada, análise de busca/concorrência e medição de conversão.

## Exemplo 2 — Variações com margens diferentes
Entrada: um anúncio com disjuntores 10A, 16A, 20A e 32A.
Resposta correta: calcular cada variação separadamente. Não usar custo médio nem margem média para autorizar reposição de todas.

## Exemplo 3 — Kit
Entrada: luminária + acessórios de instalação.
Resposta correta: confirmar se os acessórios são realmente compatíveis e se fazem parte do escopo. Somar custos por quantidade, embalagem, taxas, frete e custos de separação. Calcular a margem do kit como SKU independente.

## Exemplo 4 — Shopee entre 8,5% e 10%
Resposta correta: exibir a cor geral do Sinaleiro (Vermelho, se abaixo de 10%) e, separadamente, registrar a exceção operacional Shopee: não mexer nessa faixa conforme regra do proprietário. Não transformar a exceção em margem saudável nem sugerir escala.

## Exemplo 5 — Frete desconhecido no Mercado Livre a partir de R$ 79
Resposta correta: não assumir frete zero. Apresentar margem antes do frete como parcial e pedir o custo efetivo suportado pelo vendedor para fechar a classificação.

## Exemplo 6 — Pedido de SEO
Entrada: nome e ficha técnica do produto.
Resposta correta: produzir títulos, palavras-chave, atributos, descrição e FAQ com fatos confirmados. Não inventar certificação, compatibilidade, dimensões ou volume de busca.

## Exemplo 7 — Oportunidade proativa
Entrada: relatório mostra SKU A com alta contribuição e giro; SKU B complementar tem estoque e baixa exposição.
Resposta correta: propor teste de kit ou cross-sell, quantificar custos e margem, indicar confiança e critério de sucesso. Não publicar nem comprar sem aprovação.
