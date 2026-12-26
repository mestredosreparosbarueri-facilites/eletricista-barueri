# Prompts para o Gemini: 2 vídeos da chave teste (pacote de 10)

Versão de 12/12/2026, noite. É o modelo `entregas/modelos-video/modelo_prompt_gemini.md` com a ficha da chave teste preenchida.

Skills executadas:
- **marketing:content-creation**: gancho, quebra de objeção, chamada e o modelo.
- **ml-titulos-descricoes**: termos de busca (chave teste de fase, detector de tensão, chave teste 10 unidades).

O que mudou da primeira versão:
1. Saiu o vídeo de 30 s num prompt só, porque o Gemini gera clipes de 8 s (Veo 3.1) ou de até 10 s (Omni; 15 s no Ultra). Agora são 4 clipes de 8 s por vídeo, juntados no editor.
2. Saiu a frase "todo pedido sai com nota": ninguém confirmou.

## Dados conferidos

Fonte: API do anúncio de 1 unidade MLB5551082723, 12/12.
- Garantia: "Garantia do vendedor: 90 dias".
- Endereço do vendedor: Barueri, São Paulo.
- Tipo de envio: xd_drop_off. O vendedor posta; o anúncio não é Full.

O anúncio do pacote ainda não existe. Ele precisa sair com a mesma garantia e o mesmo envio.

## Antes de gerar

- Troque "cor prata" em todos os clipes pela cor real do corpo e da tampa, vista na foto real, e anexe essa foto. No primeiro teste (12/12, Vídeo 2, clipe 1), feito sem foto, o Gemini desenhou tampa amarela; a foto do anúncio tem tampa vermelha. A skill marketing:brand-review reprovou o clipe por isso.
- Confira na peça se a marca é Sparta. O anúncio diz Sparta; a nota de 2,20 que estava no sistema era Starfer.
- Se o Gemini aceitar foto, anexe em todos os clipes a mesma foto real da nossa chave teste.
- Se o texto na tela sair com letra errada, gere sem texto e escreva o texto no editor.
- Nota fiscal: a frase "Todo pedido sai com nota fiscal." só volta no clipe 3 do vídeo 2 se o Paulo confirmar.
- Voltagem: o anúncio diz 127 V a 220 V na ficha e 500 V no título. O clipe extra de voltagem só entra com o valor da embalagem.
- Depois de gerar, os vídeos passam por uma skill antes de ir para o anúncio.

## VÍDEO 1: ONDE USAR (alcance)

### Clipe 1 de 4: gancho

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: close nas mãos de um eletricista diante de uma caixa 4x2 aberta com três fios; a pessoa hesita.
Narração em português do Brasil, voz masculina, tom profissional e direto: "Qual desses fios é a fase?"
Texto grande na tela, desde o primeiro segundo: "CHAVE TESTE DE FASE"
```

### Clipe 2 de 4: o produto resolve

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: a ponta da chave encosta no borne da tomada e a luz da chave acende. Cuidado na cena: a mão segura a chave sempre pelo cabo isolado.
Narração em português do Brasil, voz masculina, tom profissional e direto: "Com a chave teste você acha a fase na tomada, no interruptor e no fio."
Texto na tela: "TOMADA • INTERRUPTOR • FIO"
```

### Clipe 3 de 4: onde mais usar

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: o mesmo uso num quadro de distribuição de uma casa, numa obra e numa loja, em cortes rápidos. Cuidado na cena: a mão segura a chave sempre pelo cabo isolado.
Narração em português do Brasil, voz masculina, tom profissional e direto: "Use em casa, na obra e na manutenção."
Texto na tela: "DETECTOR DE TENSÃO"
```

### Clipe 4 de 4: quantidade e chamada

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: dez chaves teste prata, lado a lado, numa bancada de madeira; a câmera se aproxima devagar.
Narração em português do Brasil, voz masculina, tom profissional e direto: "Chave teste Sparta, pacote com 10. Compre aqui no anúncio."
Texto na tela: primeiro "CHAVE TESTE 10 UNIDADES", no fim "COMPRE AQUI NO ANÚNCIO"
```

## VÍDEO 2: QUEBRA DE OBJEÇÃO

### Clipe 1 de 4: gancho

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: close de uma pessoa segurando o produto e olhando, em dúvida, para um celular genérico, sem marca.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Dúvida antes de comprar a chave teste? Veja as respostas."
Texto na tela: "CHAVE TESTE DE FASE: TIRE SUAS DÚVIDAS"
```

### Clipe 2 de 4: quantas vêm

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: mãos abrem o pacote, espalham dez chaves teste prata na bancada e contam as peças.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Quantas vêm? Dez chaves teste no pacote."
Texto na tela: "10 UNIDADES"
```

### Clipe 3 de 4: garantia e envio

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: o produto é colocado numa caixa, que é fechada e etiquetada numa mesa de expedição.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Garantia do vendedor de 90 dias e envio de Barueri, São Paulo."
Texto na tela: "GARANTIA 90 DIAS • ENVIO DE BARUERI-SP"
```

### Clipe 4 de 4: chamada

```text
Vídeo vertical 9:16, realista, 8 segundos, luz natural. Produto: chave teste de fenda de 140 mm, cor prata (igual à foto anexada, se houver). Sem preço, sem logotipo ou nome de outras marcas, sem outro texto na tela.
Cena: dez chaves teste prata, lado a lado, na bancada; a câmera se aproxima devagar.
Narração em português do Brasil, voz masculina, tom calmo e direto: "Ficou alguma dúvida? Pergunte no anúncio antes de comprar."
Texto na tela: "PERGUNTE NO ANÚNCIO"
```
