# Modelo de prompt para vídeos no Gemini (qualquer produto)

Feito em 12/12/2026. Skill executada: **marketing:content-creation**, com este modelo como texto. Ela cuidou das fórmulas de gancho e de chamada, das frases fixas e do lugar dos termos de busca.

Mudanças que a skill pediu:
- "Veja isto" virou "Veja as respostas": a chamada diz o que vem a seguir.
- "Serve em..." virou "Use em...": voz ativa, falando com o comprador.

## Por que são clipes de 8 segundos

O Gemini só gera vídeos curtos. A página de ajuda do Gemini cita 8 s no Veo 3.1. No modelo Omni cita de 3 a 10 s, ou até 15 s no plano Ultra.
- Fonte: pesquisa na web em 12/12 (https://support.google.com/gemini/answer/16126339). Eu não abri a página; confira no seu Gemini.

Por isso cada vídeo tem 4 clipes de 8 s, cerca de 32 s no total. Gere um clipe por vez e junte os 4 na ordem, no editor de vídeo.

## Como usar

1. Preencha a FICHA DO ITEM. Só ela muda de um produto para outro.
2. Em cada clipe, troque cada [CAMPO] pelo valor da ficha.
   - Jeito rápido: cole no Gemini, em modo texto, a ficha preenchida e os clipes, com a frase: "Troque cada [CAMPO] pelo valor da ficha, sem mudar nenhuma outra palavra, e me devolva os 8 prompts."
3. Gere um clipe por vez. Se o Gemini aceitar foto, anexe a mesma foto real do produto em todos os clipes.
4. Junte os clipes 1, 2, 3 e 4 de cada vídeo no editor.
5. Texto na tela: o Gemini pode errar letra ou cortar palavra (no teste de 12/12 saiu "CHAVE TESTE" sem "DE FASE"). O mais seguro é gerar o clipe sem texto e escrever o texto no editor.
6. Se o clipe tiver sobra sem fala no fim, corte essa parte no editor.
7. [PEÇA] tem que descrever a peça REAL (cor do corpo e da tampa) e ir com a foto real anexada. No teste de 12/12, sem foto, o Gemini desenhou uma chave de tampa amarela, diferente da nossa.
8. Antes de ir para o anúncio, o vídeo passa por uma skill e pela aprovação do Paulo.

## Nunca colocar no vídeo

- preço;
- número de vendas;
- avaliações;
- prazo de entrega;
- "melhor preço";
- contato fora do Mercado Livre;
- certificação;
- qualquer dado que não esteja no anúncio (API) ou na embalagem;
- foto ou texto de concorrente;
- marca de terceiros.

## FICHA DO ITEM

| Campo | O que pôr | De onde vem | Exemplo: chave teste |
|---|---|---|---|
| [PEÇA] | como a peça REAL é, com a cor do corpo e da tampa | foto real da peça | chave teste de fenda de 140 mm, corpo transparente, tampa [cor da peça real] |
| [PRODUTO] | nome falado, com "a" ou "o" na frente | anúncio | a chave teste |
| [NOME E MARCA] | nome e marca escrita na peça | embalagem | Chave teste Sparta |
| [O QUE VEM] | o que vem no anúncio, para a cena | anúncio | dez chaves teste prata |
| [QUANTAS VÊM] | a resposta falada | anúncio | Dez chaves teste no pacote. |
| [QUANTIDADE NA TELA] | texto curto | anúncio | 10 UNIDADES |
| [QUANTIDADE FALADA] | para a chamada final | anúncio | pacote com 10 |
| [QUEM USA] | quem aparece na cena | ficha | um eletricista |
| [PROBLEMA] | a cena do problema, sem o produto | ficha | uma caixa 4x2 aberta com três fios |
| [PERGUNTA DO GANCHO] | o problema em forma de pergunta, até 8 palavras | ficha | Qual desses fios é a fase? |
| [AÇÃO] | o produto funcionando, do jeito que se filma | ficha | a ponta da chave encosta no borne da tomada e a luz da chave acende |
| [CUIDADO] | regra de segurança da cena; se não houver, apague a frase | ficha | a mão segura a chave sempre pelo cabo isolado |
| [O QUE FAZ] | verbo e o que resolve | ficha | acha a fase |
| [ONDE] | onde se usa, falado | ficha | na tomada, no interruptor e no fio |
| [ONDE NA TELA] | texto curto | ficha | TOMADA • INTERRUPTOR • FIO |
| [AMBIENTES] | falado | ficha | em casa, na obra e na manutenção |
| [CENAS DOS AMBIENTES] | para a cena | ficha | num quadro de distribuição de uma casa, numa obra e numa loja |
| [TERMO PRINCIPAL] | busca principal | skill ml-titulos-descricoes (bloco D) | CHAVE TESTE DE FASE |
| [TERMO 2] | outro jeito que o comprador busca | skill ml-titulos-descricoes (bloco D) | DETECTOR DE TENSÃO |
| [TERMO QUANTIDADE] | busca com a quantidade | skill ml-titulos-descricoes (bloco D) | CHAVE TESTE 10 UNIDADES |
| [GARANTIA] | exatamente como está no anúncio | API do anúncio | Garantia do vendedor de 90 dias |
| [GARANTIA NA TELA] | texto curto | API do anúncio | GARANTIA 90 DIAS |
| [CIDADE] e [CIDADE NA TELA] | só se o anúncio NÃO for Full (se for, apague "e envio de [CIDADE]") | API do anúncio: endereço e tipo de envio | Barueri, São Paulo / BARUERI-SP |
| [NOTA] | "Todo pedido sai com nota fiscal." só com confirmação do Paulo; sem confirmação, apague | Paulo | não confirmado: apagar |

Os campos de fonte "ficha" (gancho, cenas, ação) são texto novo de cada produto. Mande a ficha preenchida ao Claude para ele passar esses campos nas skills antes de gerar.

## VÍDEO 1: ONDE USAR (alcance)

### Clipe 1 de 4: gancho

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: close nas mãos de [QUEM USA] diante de [PROBLEMA]; a pessoa hesita.
Narração em português do Brasil, voz masculina, tom profissional e direto: "[PERGUNTA DO GANCHO]"
Texto grande na tela, desde o primeiro segundo: "[TERMO PRINCIPAL]"
```

### Clipe 2 de 4: o produto resolve

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: [AÇÃO]. Cuidado na cena: [CUIDADO].
Narração em português do Brasil, voz masculina, tom profissional e direto: "Com [PRODUTO] você [O QUE FAZ] [ONDE]."
Texto na tela: "[ONDE NA TELA]"
```

### Clipe 3 de 4: onde mais usar

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: o mesmo uso [CENAS DOS AMBIENTES], em cortes rápidos. Cuidado na cena: [CUIDADO].
Narração em português do Brasil, voz masculina, tom profissional e direto: "Use [AMBIENTES]."
Texto na tela: "[TERMO 2]"
```

### Clipe 4 de 4: quantidade e chamada

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: [O QUE VEM], lado a lado, numa bancada de madeira; a câmera se aproxima devagar.
Narração em português do Brasil, voz masculina, tom profissional e direto: "[NOME E MARCA], [QUANTIDADE FALADA]. Compre aqui no anúncio."
Texto na tela: primeiro "[TERMO QUANTIDADE]", no fim "COMPRE AQUI NO ANÚNCIO"
```

## VÍDEO 2: QUEBRA DE OBJEÇÃO

### Clipe 1 de 4: gancho

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: close de uma pessoa segurando o produto e olhando, em dúvida, para um celular genérico, sem marca.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Dúvida antes de comprar [PRODUTO]? Veja as respostas."
Texto na tela: "[TERMO PRINCIPAL]: TIRE SUAS DÚVIDAS"
```

### Clipe 2 de 4: quantas vêm

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: mãos abrem o pacote, espalham [O QUE VEM] na bancada e contam as peças.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Quantas vêm? [QUANTAS VÊM]"
Texto na tela: "[QUANTIDADE NA TELA]"
```

### Clipe 3 de 4: garantia e envio

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: o produto é colocado numa caixa, que é fechada e etiquetada numa mesa de expedição.
Narração em português do Brasil, voz masculina, tom calmo e direto: "[GARANTIA] e envio de [CIDADE]. [NOTA]"
Texto na tela: "[GARANTIA NA TELA] • ENVIO DE [CIDADE NA TELA]"
```

### Clipe 4 de 4: chamada

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: [O QUE VEM], lado a lado, na bancada; a câmera se aproxima devagar.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Ficou alguma dúvida? Pergunte no anúncio antes de comprar."
Texto na tela: "PERGUNTE NO ANÚNCIO"
```

### Clipe extra (opcional): dúvida técnica

Só entra com a resposta impressa na embalagem.

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: [PEÇA] (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: close na embalagem, na parte onde está a informação.
Narração em português do Brasil, voz masculina, tom calmo e direto: "[DÚVIDA]? [RESPOSTA DA EMBALAGEM]."
Texto na tela: "[RESPOSTA CURTA]"
```

## Conferência antes de gerar

- [ ] A narração de cada clipe tem até 15 palavras (cabe em 8 s).
- [ ] Marca, quantidade e garantia batem com o anúncio e com a embalagem.
- [ ] O anúncio é Full? Então tire "e envio de [CIDADE]".
- [ ] A frase da nota fiscal só entra com confirmação.
- [ ] Os termos de busca vieram da skill ml-titulos-descricoes, rodada para esse item.
- [ ] Nada da lista "Nunca colocar no vídeo".
