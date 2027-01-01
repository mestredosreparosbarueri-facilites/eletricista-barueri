# Revisão do texto: imagens "TIRE SUAS DÚVIDAS" (piloto, 12/12/2026)

**Skills executadas**
- **amazon-listing-images**, para a imagem. Pediu:
  - tirar a resposta que não responde;
  - limitar a resposta a 2 linhas;
  - aumentar o produto;
  - usar como 2ª foto.
- **marketing:brand-review**, para o texto (este parecer). A marca não tem guia próprio, então a revisão é geral: clareza, consistência e alegações.

**Fontes**
- Ficha técnica pela API do ML (GET /items/{id}, 12/12).
- FAQ já publicado nas descrições.
- Fotos subidas em 10/12 (subir_log.json, 75 de 75 "ok").
- Nota fiscal no faturador do ML, pedidos pagos de 1 a 12/12.

## Resumo
- **Pontos fortes.** O texto é curto e claro no celular. Cada imagem responde a dúvidas reais de compra, como quantidade, tipo, voltagem e se é recarregável.
- **O que precisou mudar:**
  - 3 frases sem prova;
  - 1 corte automático que tirou a informação mais importante do interruptor;
  - repetição do que as fotos de 10/12 já mostram.
- **Situação:** tudo foi corrigido no rascunho. Nada foi para o ML.

## Achados

| # | Achado | Onde | Gravidade | Correção no rascunho |
|---|---|---|---|---|
| 1 | "Sim, todo pedido sai com nota fiscal" é uma frase absoluta. Prova: os 23 pedidos de dezembro que andaram no envio têm NF, mas 7 pedidos pagos estão sem NF e com envio parado (pending/buffered). | interruptor, luminária, estilete | Alta | Tirada da imagem de dúvidas. A nota já aparece na foto "GARANTIA E NOTA". A frase continua nas descrições e nas fotos de 10/12 e só fica com a confirmação do Paulo. |
| 2 | "indicada pelo fabricante": não está na ficha e a embalagem não foi conferida. | kit bucha | Alta | Trocada por "Não. É bucha de expansão. Para drywall, use bucha própria." (a ficha diz tipo "Expansor"). |
| 3 | "cabeça flangeada Phillips" não está na ficha nem no título. | kit bucha | Alta | Tirada: "4,0 mm de diâmetro por 35 mm de comprimento." |
| 4 | "original" não tem prova na ficha. | disjuntor | Média | Saiu junto com a pergunta da nota. |
| 5 | O corte para 2 linhas tirou "Para isso, são usados dois interruptores paralelos.", que é a frase que evita a devolução de quem compra um só. | interruptor | Média | O gerador não corta mais. Se o texto não couber, usa letra menor ou menos perguntas. |
| 6 | A imagem repete o que as fotos de 10/12 já mostram (quantidade, medida, nota). | estilete, bucha, interruptor | Média | Só gera se houver pelo menos 1 resposta nova, e as novas vêm primeiro. O estilete foi pulado (nada novo). |
| 7 | "Confira a voltagem com a gente..." não responde, e a ficha não tem voltagem. | luminária 24W | Média | Pulada. Falta a voltagem que está na caixa. |
| 8 | Unidades escritas sem espaço ("4,0mm", "35mm", "9V"), diferente das demais. | bucha, bateria | Baixa | Padronizado com espaço: "4,0 mm", "9 V". |
| 9 | "Não." seco. | pilha | Baixa | "Não. É alcalina, de uso único." (alcalina está na ficha). |
| 10 | "kit" na pergunta. | bucha | Baixa | "Quantas peças vêm?" |
| 11 | "Sim." seco (trilho DIN). | disjuntor | Baixa | Mantido: é claro e a ficha não tem dado a mais. |

## Antes e depois
- Bucha:
  - "Não. Esta bucha USAF UB é indicada pelo fabricante para bases sólidas." passou a ser "Não. É bucha de expansão. Para drywall, use bucha própria."
  - "4,0mm de diâmetro por 35mm de comprimento, cabeça flangeada Phillips." passou a ser "4,0 mm de diâmetro por 35 mm de comprimento."
- Interruptor: a resposta inteira voltou: "É o que liga e desliga a mesma lâmpada de dois pontos. Para isso, são usados dois interruptores paralelos."
- Pilha: "Não." passou a ser "Não. É alcalina, de uso único."
- Nota fiscal: as frases "Sim, todo pedido sai com nota fiscal." e "Sim, produto novo, original, com nota fiscal." saíram da imagem de dúvidas.

## Alertas legais
- **Por que as frases sem prova saíram:** o que está na foto vale como oferta (CDC, art. 30). Uma informação errada é propaganda enganosa (CDC, art. 37) e dá devolução.
- **Disjuntor:** a resposta manda confirmar com um eletricista. É um aviso de segurança e deve ficar.

## Fora da imagem (cada um precisa de aprovação separada)
- **Luminária 24W (MLB5372106907):** a ficha se contradiz. Diz "Soquete E27", "Inclui lâmpadas: Não" e "Plafon" num painel LED de 24 W, e não tem voltagem.
- **Descrições publicadas:** ainda têm "cabeça flangeada Phillips", "indicada pelo fabricante" e "original".
- **Disjuntor (MLB5634676291):** o título repete "63a 63a".

## Regras aplicadas ao lote (gerador `piloto.py`)
1. Sem pergunta de nota ou garantia, porque isso já está na foto "GARANTIA E NOTA".
2. Fora qualquer resposta com "original", "fabricante", "certificado", "homologado", "garantido", "melhor", "100%", "todo pedido", "Inmetro", "Anatel" ou "norma".
3. Fora a resposta que só manda "confirmar", "consultar" ou "perguntar".
4. Resposta nunca é cortada.
5. Mínimo de 2 respostas por imagem.
6. Em anúncio que já tem as fotos de 10/12, pelo menos 1 resposta tem que ser nova.
7. Unidades com espaço.
8. Antes de subir, **todos** os textos do lote passam pelo brand-review. Por enquanto só os 8 do piloto passaram.
