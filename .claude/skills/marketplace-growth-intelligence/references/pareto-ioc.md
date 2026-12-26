# Pareto e Índice de Oportunidade Comercial (IOC)

## Pareto
Calcular rankings independentes por:
1. Receita líquida de cancelamentos/devoluções, quando disponível.
2. Margem de contribuição total em reais.
3. Unidades vendidas.
4. Contribuição após publicidade, se a atribuição for confiável.

Para cada métrica:
- Ordenar do maior para o menor.
- Calcular participação individual.
- Calcular participação acumulada.
- Identificar SKUs que compõem aproximadamente 80%.
- Mostrar concentração e dependência de poucos produtos.

Não chamar automaticamente os 20% de produtos de "80%" sem calcular. Mostrar os percentuais reais.

## Segmentação
- Campeões: boa contribuição total e demanda comprovada.
- Oportunidades: boa margem unitária, baixa participação ou baixa exposição.
- Atratores: geram tráfego/venda e podem apoiar cross-sell, mesmo sem serem os maiores geradores de contribuição.
- Drenos: baixa ou negativa contribuição, devoluções ou custo operacional alto.
- Estoque parado: cobertura elevada e baixo giro.
- Risco de ruptura: estoque baixo frente ao ritmo de vendas e prazo de reposição.

## IOC — versão inicial
O IOC é um índice de priorização, não uma verdade financeira e não substitui o Sinaleiro.

Pontuação proposta, de 0 a 100:
- 25 pontos: contribuição/margem e segurança do Sinaleiro.
- 20 pontos: demanda/giro comprovado.
- 15 pontos: tendência de vendas.
- 15 pontos: espaço competitivo/diferenciação.
- 10 pontos: potencial de kit/cross-sell.
- 10 pontos: disponibilidade e viabilidade de estoque.
- 5 pontos: esforço de execução (maior facilidade, maior nota).

Se qualquer dimensão não tiver dados, não inventar nota. Mostrar IOC parcial ou `NÃO CALCULÁVEL`, com dimensões ausentes.

### Travas de governança
- SKU vermelho: IOC não pode recomendar escala ou compra. Pode recomendar correção, negociação de custo ou liquidação autorizada.
- SKU verde sem vendas: não recomendar compra adicional; recomendar teste de demanda limitado.
- SKU laranja: priorizar proteção de margem, renegociação de custo e teste controlado.
- SKU amarelo: buscar melhoria de preço, mix, exposição e eficiência.
- SKU verde com vendas consistentes: avaliar escala, estoque e mídia.

A pontuação não pode superar as travas do Sinaleiro.

## Saída
Mostrar:
- SKU/variação/canal.
- Sinaleiro e status do custo.
- Métrica Pareto em que se destaca.
- IOC e confiança.
- Evidência.
- Ação imediata.
- Dados ainda necessários.
