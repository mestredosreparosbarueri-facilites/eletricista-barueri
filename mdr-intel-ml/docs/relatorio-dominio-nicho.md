# Quem domina o nicho — Mercado Livre (20/12/2026)

Fontes (GET, token do vendedor, 20/12/2026 19:17–19:30 UTC): `/highlights/MLB/category/{cat}` (42 categorias com 200, 2 com 404), `/products/{id}` (502 produtos do top 20: 497×200, 5×404), `/items/{id}/price_to_win?siteId=MLB&version=v2` (86 anúncios nossos de catálogo, 86×200). Log de cada chamada: scratchpad `f0b/chamadas.jsonl`.

## O que NÃO foi possível obter (DADO AUSENTE)

- **Vendedores que mais aparecem no top 20**: o top 20 devolve só ids de produto/anúncio. `/items/{id}` de outro vendedor → 403 access_denied; `/user-products/{id}` → 403; `buy_box_winner` de `/products/{id}` → null nos 497 produtos; `/products/{id}/items` → 403 PolicyAgent. Ver `research/bloqueios.md`.
- **Preço médio do top 20 e % em Full**: mesmos bloqueios. Não calculado.

Por isso, abaixo vai o que a API entrega: **marca** dominante (atributo BRAND dos produtos de catálogo do top 20) e o diagnóstico dos **nossos** catálogos.

## 1. Marcas que dominam o top 20, por grupo

Contagem só das posições do tipo PRODUCT (página de catálogo). % = sobre os produtos de catálogo do grupo.

### Elétrica — 11 categorias, 220 posições (catálogo 150, user product 52, anúncio 18)

| Marca | posições | % |
|---|---|---|
| Elgin | 11 | 7% |
| Clamper | 11 | 7% |
| Novadigital | 11 | 7% |
| Tramontina | 10 | 7% |
| 3M | 9 | 6% |
| BestCon | 6 | 4% |
| Minipa | 6 | 4% |
| Avant | 4 | 3% |

Páginas de catálogo onde temos anúncio, dentro do top 20: Fitas Isolantes posição 16 (MLB8090606578).

### Hidráulica — 2 categorias, 40 posições (catálogo 28, user product 11, anúncio 1)

| Marca | posições | % |
|---|---|---|
| Lorenzetti | 8 | 29% |
| Fame | 4 | 14% |
| Zagonel | 3 | 11% |
| Tigre | 2 | 7% |
| Astra | 2 | 7% |
| Dami | 2 | 7% |
| Sintex | 1 | 4% |
| Enerbras | 1 | 4% |

Páginas de catálogo onde temos anúncio, dentro do top 20: Elétricos posição 1 (MLB5726788387), Elétricos posição 10 (MLB8190261140).

### Ferramentas — 19 categorias, 380 posições (catálogo 223, user product 152, anúncio 5)

| Marca | posições | % |
|---|---|---|
| Vonder | 16 | 7% |
| Bosch | 14 | 6% |
| The Black Tools | 13 | 6% |
| Tramontina | 11 | 5% |
| Gedore | 10 | 4% |
| Makita | 10 | 4% |
| Wap | 8 | 4% |
| MFL | 6 | 3% |

Páginas de catálogo onde temos anúncio, dentro do top 20: Brocas posição 6 (MLB5551044139).

### Ferragens — 10 categorias, 200 posições (catálogo 123, user product 73, anúncio 4)

| Marca | posições | % |
|---|---|---|
| Tekbond | 20 | 16% |
| Intelbras | 8 | 7% |
| sem marca | 6 | 5% |
| 3M | 5 | 4% |
| MGM | 5 | 4% |
| Jomarca | 3 | 2% |
| MIX COMÉRCIO TC | 3 | 2% |
| Loctite | 2 | 2% |

Páginas de catálogo onde temos anúncio, dentro do top 20: nenhuma.

Observação: "sem marca" e nomes de loja (ex.: MIX COMÉRCIO TC) são o valor do atributo BRAND como veio da API.

## 2. Nossos anúncios de catálogo: onde perco e por quê

86 anúncios de catálogo: **18 ganhando**, **1 empatado**, **67 perdendo** (`status` do price_to_win).

Motivo, comparando nosso preço e vantagens (boosts "boosted") com os do vencedor:

- **8 perdem com preço MENOR que o do vencedor**: o vencedor tem vantagem que nós não temos (frete grátis em todos; Full em 1). Não é preço.
- **41 perdem só por preço**: vencedor mais barato e sem vantagem a mais.
- **18 perdem por preço + vantagem** (vencedor mais barato e com Full, frete grátis ou mesmo dia).
- Vantagens que o vencedor tem e nós não (nos 67): Full 16, Frete grátis 8, Envio no mesmo dia 2.
- **10 "preço para ganhar" suspeitos** (menos de 50% do nosso preço, ex.: R$ 1,06 para um interruptor de R$ 17,04): marcados, não seguir (regra da skill).
- Margem no preço para ganhar: **não calculada** aqui (Sinaleiro exige custo da NF por item; fica para a próxima rodada se você pedir).

### 2a. Perdemos mesmo sendo mais baratos (o vencedor tem frete grátis)

| Anúncio | Produto | Nosso preço | Preço do vencedor | Falta para nós |
|---|---|---|---|---|
| MLB7790910310 | Interruptor Simples Linha Ouro Branca Modular | 17.04 | 19.00 | Frete grátis |
| MLB5378326649 | Estilete Profissional Emborrachado 18mm Trava | 14.54 | 19.00 | Frete grátis |
| MLB7859928622 | Alicate Corte Diagonal 6'' Bicolor - Excellen | 18.32 | 19.04 | Frete grátis |
| MLB7985509070 | Adaptador Sds Plus Para Mandril 1/2 Pol. Star | 15.82 | 19.90 | Frete grátis |
| MLB5551685541 | Sifão Sanfonado Krona Universal Branco 73cm P | 12.38 | 19.00 | Frete grátis |
| MLB5588827761 | Detector De Tensão Luminoso Starfer Chave Tes | 13.09 | 21.99 | Frete grátis |
| MLB5611819887 | Cola Instantânea Líquida Unipega 007 20g Supe | 13.44 | 19.00 | Frete grátis,Full |
| MLB5679175475 | Interruptor Simples Linha Ouro Branca Modular | 17.04 | 19.00 | Frete grátis |

Leitura (suposição, não verificado): nestes itens de ticket baixo o vencedor está em R$ 19,00–21,99 **com frete grátis**; nós em R$ 12,38–18,32 sem frete grátis. O ML premia o frete grátis acima do preço. Custo de oferecer frete grátis nesses itens: não calculado.

### 2b. Todos os 67 que perdem

| Anúncio | Produto | Nosso | Vencedor | Preço p/ ganhar | Vantagem que falta |
|---|---|---|---|---|---|
| MLB5372142445 | Luminária Led Painel 24w Quadrado Parede Luz  | 54.27 | 46.90 | 45.79 | — |
| MLB5378148515 | Disjuntor Bipolar Din Curva C 6a Lukma | 45.02 | 36.47 | 35.87 | — |
| MLB5378171081 | Disjuntor Bipolar Elitek 32a Curva C 6ka | 41.22 | 32.99 | 32.20 | — |
| MLB5378326649 | Estilete Profissional Emborrachado 18mm Trava | 14.54 | 19.00 | 0.90 (suspeito) | Frete grátis |
| MLB5438127137 | Trena Emtop 3m X 16mm Emborrachada Aço Auto-t | 26.81 | 25.14 | 24.29 | — |
| MLB5438244247 | Alicate Universal Profissional 8 Polegadas Ed | 31.32 | 25.60 | 24.46 | Mesmo dia |
| MLB5549881193 | Dispositivo Protetor De Surto Dps 12ka 275v C | 52.45 | 35.46 | 34.42 | — |
| MLB5549915929 | 10 Rolos Fita Isolante 10m X 18mm Branca Blac | 47.74 | 37.94 | 37.29 | — |
| MLB5549935975 | Disjuntor Automático Elitek Ed6 125a Bipolar  | 142.70 | 107.94 | 106.00 | — |
| MLB5550003203 | Kit 5 Cola Instantânea Tekbond 793 20g Transp | 66.09 | 41.55 | 40.78 | — |
| MLB5551044139 | Jogo Broca Widia Concreto 5 Pecas 4a10mm - Ma | 46.88 | 34.50 | 32.23 | Full |
| MLB5551044635 | Nível Western Ht-12 30cm 3 Bolhas Plástico Co | 28.77 | 19.00 | 17.98 | — |
| MLB5551082723 | Chave Teste De Energia Eletrica 140mm 500v Pr | 22.15 | 19.00 | 18.68 | — |
| MLB5551685541 | Sifão Sanfonado Krona Universal Branco 73cm P | 12.38 | 19.00 | 0.77 (suspeito) | Frete grátis |
| MLB5556462627 | Nível Western Ht-12 30cm 3 Bolhas Plástico Co | 26.83 | 19.00 | 18.44 | — |
| MLB5588827761 | Detector De Tensão Luminoso Starfer Chave Tes | 13.09 | 21.99 | 3.27 (suspeito) | Frete grátis |
| MLB5588839477 | Caneta Digital P/ Teste De Voltagem E Corrent | 22.09 | 19.00 | 17.94 | Full |
| MLB5588839491 | Aparelho De Teste Voltagem Elétrica 110 - 460 | 29.94 | 20.49 | 18.71 | Full |
| MLB5600873261 | Modulo Rad Modular Br1803377 1tomada 20a Verm | 17.13 | 16.56 | 16.05 | — |
| MLB5611819887 | Cola Instantânea Líquida Unipega 007 20g Supe | 13.44 | 19.00 | 13.44 | Frete grátis,Full |
| MLB5626021603 | Disjuntor Curva C Bipolar 63a Din Lukma | 45.02 | 30.59 | 30.24 | — |
| MLB5652764131 | Disjuntor Mono 1p 25a 3ka Steck Sdd61c25 | 22.14 | 19.00 | 17.98 | Full |
| MLB5679175369 | Disjuntor Automático Monopolar Steck De 10a P | 20.30 | 19.00 | 18.39 | Full |
| MLB5679175475 | Interruptor Simples Linha Ouro Branca Modular | 17.04 | 19.00 | 1.06 (suspeito) | Frete grátis |
| MLB5679175519 | Talhadeira Sds Plus 250 Mm 7032055 Mtx | 26.99 | 19.00 | 18.55 | — |
| MLB5679175571 | Disjuntor Unipolar Trilho Din Steck Sd61c40a  | 24.18 | 19.70 | 18.13 | Full |
| MLB5679175665 | Plafon Led Embutir Quadrado Blumenau 18w 6500 | 33.75 | 19.50 | 18.98 | — |
| MLB5688152531 | Kit Aplicador De Silicone Durax E 5 Pu40 Prat | 131.12 | 126.18 | 125.00 | — |
| MLB5695040667 | Disjuntor Din 63a Bifasico Curva C - Steck Sd | 69.99 | 39.97 | 39.36 | — |
| MLB7790689746 | Painel Led Quadrado Blumenau 24w 6500k Branco | 45.58 | 30.03 | 28.48 | Full |
| MLB7790693568 | Painel Led De Sobrepor Quadrado 12w Branco Fr | 39.99 | 22.10 | 21.86 | — |
| MLB7790791300 | Pilha Alcalina Aaa Lr03 1.5v Palito 4 Unidade | 26.65 | 19.02 | 19.15 | — |
| MLB7790840900 | Bateria Black & Decker High Ultra Alkaline -  | 30.07 | 22.50 | 21.61 | — |
| MLB7790910310 | Interruptor Simples Linha Ouro Branca Modular | 17.04 | 19.00 | 1.06 (suspeito) | Frete grátis |
| MLB7796737748 | Spot Led Embutir Redondo 6w 6500k Branco Blum | 21.30 | 18.77 | 17.97 | — |
| MLB7796891330 | Mini Disjuntor Bipolar 25a 3ka Curva C 415v E | 69.99 | 33.90 | 33.35 (suspeito) | — |
| MLB7797123272 | Alicate Amperímetro Digital Foxlux Multímetro | 75.19 | 53.90 | 52.28 | Full |
| MLB7859928622 | Alicate Corte Diagonal 6'' Bicolor - Excellen | 18.32 | 19.04 | 1.14 (suspeito) | Frete grátis |
| MLB7984303866 | Plafon Led Embutir Quadrado Blumenau 18w 6500 | 33.75 | 19.50 | 18.98 | — |
| MLB7984313078 | Disjuntor Bipolar Elitek 80a 415v Curva C 10k | 144.32 | 78.90 | 77.79 | — |
| MLB7984386916 | Kit 3 Cola Adesivo Instantâneo Tekbond 793 20 | 43.10 | 43.10 | 42.42 | — |
| MLB7985509070 | Adaptador Sds Plus Para Mandril 1/2 Pol. Star | 15.82 | 19.90 | 1.97 (suspeito) | Frete grátis |
| MLB7985509164 | Sifão Copo Extensivo Universal Luconi Branco | 49.99 | 19.62 | 18.74 (suspeito) | — |
| MLB7985509276 | Jogo De Chave De Fenda E Philips 6 7pz Eda Pe | 47.94 | 30.90 | 29.21 | Full |
| MLB7985509644 | Caixa Tomada Externa 10a Radial Sistema X Bra | 21.39 | 19.00 | 18.71 | — |
| MLB7985532436 | Antena Digital Pix 4k Ultra Hd Interna Extern | 38.81 | 18.00 | 20.61 | — |
| MLB8027063686 | Chave De Fenda - Isolada - 1/8 X6 - Sata | 27.76 | 20.84 | 19.95 | — |
| MLB8027075746 | Chave Phillips Nº1 3/16'' X 4'' (5 X 100mm) S | 23.57 | 19.26 | 19.15 | — |
| MLB8027075766 | Chave De Fenda 3/16 X 5 Sata St61340 | 21.86 | 19.21 | 19.12 | — |
| MLB8027075780 | Jogo Chave Fenda Phillips Eda 6 Peças Cabo Bo | 58.52 | 34.00 | 32.91 | Mesmo dia |
| MLB8027088750 | Chave De Fenda Isolada Sata 1/4 X6  Para 1000 | 37.56 | 26.12 | 24.64 | Full |
| MLB8042085610 | Tomada 3 Pólos 10a Branco Radial Linha Pérola | 16.96 | 12.00 | 11.66 | — |
| MLB8042086116 | Spot De Led Blumenau Mr16 Quadrado 6w 6500k 1 | 21.17 | 19.27 | 19.18 | — |
| MLB8042096046 | Spot De Led De Embutir Redondo Branca Eco 3w  | 19.22 | 19.00 | 18.61 | — |
| MLB8054236564 | Conj Placa 4x4 P/ 2 Módulos Horizontais Linha | 29.06 | 20.29 | 19.97 | — |
| MLB8069788954 | Kit 5 Caixa De Embutir 4x2 Amarela Tramontina | 20.88 | 19.99 | 19.57 | — |
| MLB8090606578 | Fita Dupla Face 3m Uso Interno 5 Metros 12mm  | 29.99 | 24.29 | 22.49 | Full |
| MLB8090606658 | Silicone Orbived Uso Geral Acético 240g Branc | 26.12 | 21.55 | 21.22 | — |
| MLB8129320576 | Jogo De Chave De Fenda E Philips 6 7pz Eda Pe | 47.94 | 30.90 | 29.21 | Full |
| MLB8129320620 | Disjuntor Monopolar Steck Serie 6ka Curva C 4 | 29.08 | 25.05 | 26.35 | — |
| MLB8129320742 | Disjuntor Bipolar Elitek 80a 415v Curva C 10k | 144.32 | 78.90 | 77.79 | — |
| MLB8129320764 | Disjuntor Din Monopolar Curva C 16a Steck | 22.14 | 19.00 | 17.98 | Full |
| MLB8129320810 | Abraçadeira Nylon 280 X 4,8mm Foxlux Branca 1 | 42.82 | 30.80 | 30.10 | — |
| MLB8129320846 | Abracadeira Nylon Foxlux Branca 3,5mmx280mm C | 37.35 | 31.66 | 33.84 | — |
| MLB8135363614 | Painel Led Quadrado Blumenau 24w 6500k Branco | 48.85 | 30.03 | 29.00 | Full |
| MLB8139055478 | Kit Aplicador De Silicone Durax E 3 Pu40 Prat | 93.54 | 88.60 | 88.42 | — |
| MLB8149990976 | Disjuntor Bipolar 50a Curva C 3ka Din Steck S | 78.99 | 34.45 | 33.32 (suspeito) | Full |

## 3. Tamanho do catálogo do nicho (buscador de produtos)

`/products/search?status=active&site_id=MLB&q=` — `paging.total` (10000 parece ser o teto devolvido; suposição):

| Busca | produtos de catálogo |
|---|---|
| disjuntor | 7908 |
| interruptor | 1 |
| tomada | 10000 |
| chuveiro eletrico | 10000 |
| fita isolante | 10000 |
| luminaria plafon | 6540 |
| broca | 10000 |
| alicate | 10000 |
| silicone | 2 |
| cola instantanea | 10000 |
