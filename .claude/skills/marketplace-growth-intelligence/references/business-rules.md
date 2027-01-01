# Regras de negócio — Sinaleiro e rentabilidade

Versão de referência: regra informada pelo usuário em 08/12/2026. Não alterar limites ou tarifas sem autorização expressa e validação da vigência.

**REGRA MÁXIMA DE MARGEM (Paulo, 25/12/2026), PARA SEMPRE.** Texto do Paulo: "Sempre como regra máxima, margem sempre em cima do custo do produto, não do preço cheio depois de taxas e impostos. Grave , para sempre".
- Margem = lucro ÷ custo do produto. NUNCA lucro ÷ preço de venda. Vale para preço, desconto, promoção, Ads, Sinaleiro, relatório e qualquer conta.
- Lucro = preço − tarifa − frete − etiqueta/embalagem − 4% de Simples − custo do produto. Com ACOS, tirar também os 10% do preço e dividir pelo mesmo custo.
- Número de ferramenta que calcula margem sobre o preço (ex.: AdMan) não é a margem do Paulo: recalcular sobre o custo antes de mostrar.
- Erro de 25/12 (não repetir): apliquei os descontos pedidos como % do preço cheio; o Paulo falava em cima da margem. Quando ele pedir desconto a partir da lista de margens, tirar os pontos da margem sobre o custo, mostrar o preço e a margem que sobram e só então gravar com o "sim" dele.

## 1. Sinaleiro por variação e canal

| Cor | Margem de contribuição | Diretriz |
|---|---:|---|
| Vermelho | abaixo de 10% | Não escalar nem comprar estoque. Corrigir preço para sair do vermelho ou, somente por ordem do usuário, liquidar a 5%. |
| Laranja | 10% a abaixo de 15% | Atenção; margem mínima aceitável, sem folga. |
| Amarelo | 15% a abaixo de 20% | Margem mediana/regular. |
| Verde | 20% ou mais | Margem boa; avaliar avanço e escala, condicionados à demanda comprovada. |

**ATUALIZAÇÃO (Paulo, 22/12/2026) — Sinaleiro sem ACOS.** Texto do Paulo: "quando criamos o sinaleiro ele não levava em conta acos". As cores desta tabela usam a margem SEM ACOS (lucro ÷ custo, sem descontar publicidade). Mostrar sempre, em linha separada, o ACOS (padrão 10% do preço para itens no Ads) e a margem depois do Ads. Fórmula de preço vigente desde 19/12: P = (custo × (1 + m) + frete da API + 1,50 + tarifa fixa) ÷ (1 − 10% ACOS − %tarifa ML − 4%); fora do Ads, sem os 10%. (Paulo, 22/12) Piso de 15% e teto de 20% são sem ACOS; os 10% de ACOS entram só no preço do anúncio que está no Ads.

A margem é calculada por variação/SKU, não apenas por anúncio. Ex.: cada amperagem de disjuntor deve ter seu próprio cálculo.

Margem verde sem venda não autoriza compra de estoque: primeiro provar demanda.

## 2. Validação de custo
Custo só é confirmado após conferência em:
- Nota fiscal.
- XML da NF-e.
- Etiqueta da prateleira.
- Confirmação expressa do usuário.

Todo custo deve carregar status `CONFIRMADO` ou `PROVISÓRIO`, fonte e data de conferência. Custo provisório não deve sustentar decisão definitiva de compra ou escala.

Custo de kit nunca pode ser tratado como unitário. Custo do kit = soma de (quantidade de cada componente × custo unitário confirmado), mais custos adicionais aplicáveis.

## 3. Mercado Livre — regra-base fornecida

**PRECIFICAÇÃO (Paulo, 13/12/2026), INEGOCIÁVEL: seguir literalmente; não mudar sem o Paulo concordar.** Texto do Paulo: "Taxa da plataforma+ taxa de envio+ custo fixo etiqueta e embalagem 0,65. Custo do  produto+ margem apenas em cima do produto ( sempre confirmar a margem desejada) + 4 imposto simples nacional em cima do valor total da nota." Preço = taxa da plataforma + taxa de envio + 0,65 (etiqueta e embalagem) + custo do produto (NF) + margem + 4% do Simples Nacional sobre o valor total da nota. Margem só sobre o custo do produto: lucro = preço − taxa da plataforma − taxa de envio − 0,65 − 4% do preço − custo do produto; margem = lucro ÷ custo do produto. Preço para a margem m: P = (custo × (1 + m) + 0,65 + taxa de envio + tarifa fixa) ÷ (1 − %tarifa − 4%), resolvido na faixa de tarifa e frete da API. A margem desejada é SEMPRE confirmada com o Paulo antes de precificar (nunca assumir uma). Substitui a regra de 13/12 de margem sobre mercadoria + imposto + 0,65. Calculadora: scratchpad/refaz1212/calc.py (campo `margem` = lucro ÷ custo; `preco_alvo` só roda com a margem confirmada). As fórmulas de MC/P abaixo ficam só como histórico.
Margem em reais:
`MC = preço - custo_produto - Simples - comissão_ML - custo_fixo - embalagem_etiqueta - frete_vendedor - outros_custos_variáveis`

Premissas fornecidas:
- Simples Nacional: 4% do preço.
- Taxa ML: 13,5% do preço.
- Embalagem: R$ 0,50.
- Etiqueta: R$ 0,15.
- Total embalagem + etiqueta: R$ 0,65.

Custo fixo informado:
- Preço abaixo de R$ 12,50: 50% do preço.
- R$ 12,50 a R$ 28,99: R$ 6,25.
- R$ 29,00 a R$ 49,99: R$ 6,50.
- R$ 50,00 a R$ 78,99: R$ 6,75.
- A partir de R$ 79,00: sem custo fixo nesta regra-base; frete grátis pago pelo vendedor deve ser considerado como custo variável real.

**PRIORIDADE (aprovado pelo Paulo em 11/12/2026): comissão e tarifa fixa vêm da API, não desta tabela.**
- Consultar `GET /sites/MLB/listing_prices?price={P}&listing_type_id={tipo}&category_id={categoria}`: usar `sale_fee_details.percentage_fee` (comissão real) e `sale_fee_details.fixed_fee` (tarifa fixa real) para cada preço analisado.
- Conferir com a `sale_fee` dos pedidos reais (`/orders/search`), por unidade.
- Frete do vendedor: usar o custo real do envio (`/shipments/{id}/costs`, campo `senders[].cost` do vendedor), inclusive abaixo de R$ 79,00. Em pedido de carrinho (pack), o frete é do pacote: marcar como rateio não verificado.
- A tabela acima (13,5% e custo fixo por faixa) só vale como estimativa quando a API não responder; nesse caso marcar a margem como "estimada, não verificada".
- Prova (painel 12W MLB7790693568, 11/12/2026): API deu 11,5% e tarifa fixa R$ 0 de R$ 12,99 para cima (R$ 6,24 a R$ 12,49); os pedidos confirmaram 11,5%. A tabela fixa tinha levado a um prejuízo calculado de R$ 226 que não existia (o real foi cerca de −R$ 11, por causa do frete).
- Preço por quantidade (B2B) e cupom de vendedor incidem sobre o preço já em oferta: calcular a margem no preço final empilhado.

Atenção: acima de R$ 79,00, não assumir frete igual a zero. Se o custo de frete suportado pelo vendedor não estiver disponível, informar que a margem é parcial e não classificar como definitiva.

### Fórmulas antigas REVOGADAS (Paulo, 25/12/2026)
As fórmulas com divisor 0,725 (10%) e 0,625 (20%) calculavam margem sobre o preço. Não usar. Vale só a margem sobre o custo do produto, com a fórmula aprovada em 19/12/2026 no CLAUDE.md.

### Cálculo correto por faixa
Para preço abaixo de R$ 12,50, com custo fixo igual a 50% do preço:
`MC = P - C - 0,04P - 0,135P - 0,50P - 0,65`
`MC = 0,325P - C - 0,65`

Para as demais faixas com custo fixo fixo:
`MC = 0,825P - C - F - 0,65`

Para preço a partir de R$ 79:
`MC = 0,825P - C - 0,65 - frete_vendedor - outros_custos_variáveis`

A classificação percentual é `MC / C × 100` (C = custo do produto; Paulo, 25/12/2026), desde que todos os custos necessários estejam contemplados. Se houver custo variável desconhecido, mostrar margem parcial e status `INCOMPLETA`.

A fórmula de preço-alvo deve ser resolvida dentro da faixa correspondente e validada contra os limites da faixa. Se o preço calculado cair em outra faixa, recalcular com a regra dessa outra faixa.

## 4. Shopee — regra-base fornecida
Margem em reais:
`MC = preço - custo_produto - comissão_Shopee - Simples - embalagem_etiqueta - outros_custos_variáveis`

Premissas informadas pelo usuário, vigentes desde 01/10/2026 (validar antes de uso operacional):
- Simples Nacional: 4%.
- Embalagem + etiqueta: R$ 0,65.
- Até R$ 79,99: 20% + R$ 4,50.
- R$ 80,00 a R$ 99,99: 14% + R$ 16,00.
- R$ 100,00 a R$ 199,99: 14% + R$ 20,00.
- R$ 200,00 ou mais: 14% + R$ 26,00.

Diretriz comercial informada:
- Margem mínima de referência: 10%.
- Teto de 14% somente com oportunidade de mercado contra a concorrência.
- Margem entre 8,5% e 10%: não mexer.

A regra de 8,5% a 10% deve ser tratada como exceção operacional específica da Shopee, não como alteração das cores gerais do Sinaleiro. Exibir as duas informações sem confundi-las.

## 5. Dados que devem ser separados
Sempre separar:
- Canal.
- SKU.
- Variação.
- Anúncio/catálogo.
- Preço praticado.
- Custo do produto.
- Comissão percentual.
- Tarifa fixa.
- Imposto.
- Frete efetivamente suportado.
- Embalagem.
- Etiqueta.
- Publicidade atribuída.
- Devoluções/perdas, quando disponíveis.

Não incluir custo duas vezes. Não assumir que comissão, frete ou tarifa são constantes se a plataforma os variar por categoria, modalidade, preço ou campanha.
