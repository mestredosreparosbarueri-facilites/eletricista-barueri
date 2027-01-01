# Fotos explicativas: pacote com 10 chaves teste (Mercado Livre)

12/12/2026. Skills executadas:
- **amazon-listing-images**: plano de fotos. Adaptado ao padrão já aprovado nos kits (imagens de 1200×1200 px, faixa laranja com letra branca, fonte DejaVu Sans Bold).
- **marketing:brand-review**: revisão do clipe do Gemini (parte C).

Regra: só entra foto da NOSSA peça. Hoje não temos nenhuma:
- a foto do anúncio MLB5551082723 é a do catálogo do Mercado Livre (500×497, tampa vermelha);
- o clipe do Gemini desenhou uma chave de tampa amarela.

Nenhuma das duas mostra como é a peça que temos em estoque (102 unidades).

## A) Fotos reais para tirar com o celular

Servem para o anúncio e, anexadas no Gemini, para o vídeo mostrar a peça certa.

Como tirar:
- luz do dia perto de uma janela, sem flash;
- fundo de cartolina ou folha branca;
- celular na resolução máxima, tocando na tela para focar.

| # | Foto | Para que serve |
|---|---|---|
| 1 | As 10 chaves lado a lado, vistas de cima, no fundo branco, ocupando quase a foto toda | capa; referência do Gemini |
| 2 | Uma chave inteira deitada de lado, no fundo branco, de ponta a ponta | partes; referência do Gemini |
| 3 | Close da ponta de fenda | partes |
| 4 | Close do topo (tampa, e o contato de metal se tiver) e do clipe, se tiver | partes |
| 5 | Close da janela da lâmpada | partes |
| 6 | A chave ao lado de uma régua ou trena, com os 140 mm visíveis | medidas |
| 7 | Embalagem, frente e verso, com marca, tensão e modo de uso legíveis | conferir marca, tensão e modo de uso |
| 8 | Em uso, feito por quem é do ramo: ponta na tomada e lâmpada acesa | como usar; onde usar |
| 9 (opcional) | Em uso no interruptor ou no quadro | onde usar |
| 10 | O pacote com as 10, como vai para o comprador | o que vem |

## B) As 8 imagens do anúncio

Pensadas para o celular: uma mensagem por imagem, letra grande e alto contraste.

| # | Imagem | Texto | Depende de |
|---|---|---|---|
| 1 | Capa: as 10 chaves no fundo branco | sem texto | foto 1 |
| 2 | O que vem | "10 CHAVES TESTE" e "10× chave teste de fenda 140 mm" | fotos 1 e 10 |
| 3 | Como achar o fio fase | "COMO ACHAR A FASE" e 2 ou 3 passos copiados da embalagem | foto 8 e modo de uso da embalagem (foto 7) |
| 4 | Conheça as partes | setas: ponta de fenda • lâmpada • tampa ou contato • clipe | fotos 2 a 5; cada parte conferida na peça |
| 5 | Onde usar | "TOMADA • INTERRUPTOR • QUADRO • FIO" | fotos 8 e 9 |
| 6 | Medidas e tensão | "140 mm" e a tensão da embalagem | foto 6 e foto 7 (ficha diz 127 a 220 V; título diz 500 V) |
| 7 | Para a equipe | "UMA PARA CADA TÉCNICO E RESERVA NA CAIXA" | foto 1 ou 10 |
| 8 | Compra segura | "GARANTIA DO VENDEDOR 90 DIAS • ENVIO DE BARUERI-SP • PERGUNTE NO ANÚNCIO" ("NOTA FISCAL" só com confirmação do Paulo) | API (garantia e envio); Paulo (nota) |

Fica de fora:
- comparação com outras marcas;
- "melhor" e certificação;
- avaliações, número de vendas e preço;
- foto ou texto de concorrente.

## C) Clipe do Gemini (Vídeo 2, clipe 1): revisão da skill marketing:brand-review

Medido: 10,03 s, 720×1280, 24 fps, com áudio.
- Fala (faster-whisper): "Dúvida antes de comprar chave teste? Veja as respostas!" (0,0 a 4,8 s).
- Texto na tela: "CHAVE TESTE: TIRE SUAS DÚVIDAS".

**Veredito: não vai para o anúncio como está.**

| Problema | Onde | Gravidade | O que fazer |
|---|---|---|---|
| Peça de tampa amarela. A foto do anúncio tem tampa vermelha, e a peça real não foi fotografada | o clipe todo | Alta: o comprador pode receber peça diferente da do vídeo (risco de reclamação e devolução) | Gerar de novo com a foto real 2 anexada e a cor real em [PEÇA] |
| Texto na tela sem "DE FASE" (o termo principal de busca) | 0 a 10 s | Média | Gerar sem texto e escrever "CHAVE TESTE DE FASE: TIRE SUAS DÚVIDAS" no editor |
| A fala acaba em 4,8 s; sobram 5,2 s sem fala | 4,8 a 10 s | Média | Cortar o clipe em cerca de 5 s no editor e emendar o clipe 2 |
| Celular com desenho de iPhone (produto de outra marca, sem logotipo) | o clipe todo | Baixa | Pedir "celular genérico, sem marca" (já está no modelo) |
| Fala sem o "a" ("comprar chave teste") e com exclamação | 0 a 4,8 s | Baixa | Pode ficar |

O que está bom:
- pergunta clara no primeiro segundo;
- texto legível e sem erro de grafia;
- sem preço e sem promessa;
- formato 9:16.
