# Revisão do lote "TIRE SUAS DÚVIDAS" (skill marketing:brand-review, 12/12/2026)

- **Modelo:** é o do piloto, aprovado pelo Paulo em 12/12 ("APROVADO"). A subida no ML só acontece com o "sim" final dele.
- **Conferência:** feita pela API do ML, só leitura. Cada resposta foi cruzada com o título, a ficha técnica e as variações do anúncio (`confere.json`).
- **Resultado final:**
  - 149 imagens, com 343 perguntas e respostas: 45 imagens com 3 e 104 com 2.
  - 49 anúncios próprios ficaram de fora: 39 têm menos de 2 respostas válidas no FAQ e 10 não têm nada novo além das fotos de 10/12.

## Resumo
- **Pontos fortes:**
  - As respostas são curtas e diretas, e quase todas batem com a ficha técnica.
  - As alegações sem número também foram conferidas na ficha: bivolt, sobrepor/embutir, LED integrado, polegadas, USB, magnético, tempo de secagem e se aceita pintura.
- **O que mudou:** saíram 23 respostas sem prova ou evasivas, 40 tiveram a faixa de voltagem corrigida e 13 perderam a referência a etiqueta.

## Achados

| Achado | Onde | Gravidade | Decisão |
|---|---|---|---|
| Tamanho do corte no forro ("205 x 205 mm" / "275 x 275 mm") sem fonte. Medida errada estraga o forro. | 16 painéis de embutir | Alta | Tirado até conferir na caixa |
| O FAQ diz que vem "1 jogo de chaves com 3 peças", mas a ficha (Kit H1) é sifão + veda rosca + chave 8 em 1 | kit sifão MLB5688149061 | Alta | Tirado. **A descrição publicada pode estar errada** |
| Saída "DN 38, 40, 48 e 50" sem fonte | kit sifão MLB5688149061 | Alta | Tirado até conferir na caixa |
| "A fita é 3M original?" e "50 buchas e 50 parafusos" sem ficha | kit nível MLB5688134881 | Alta | Tirado |
| "A embalagem indica uso interno" e "fixação permanente, conforme a embalagem" | fita 3M VHB 4910 MLB5634385185 | Alta | Tirado até conferir na embalagem |
| "Isolado para até 1000 V" bate com a ficha, mas é alegação de segurança elétrica | alicate Emtop MLB5556546475 | Alta (segurança) | Fora até o Paulo conferir na embalagem |
| "Bivolt (100-240 V)", mas a ficha dos 40 diz 127/220V | 40 painéis Blumenau | Média | Corrigido: "Sim, é bivolt (127/220 V)." |
| "Exatamente a quantidade do kit que você escolher" não responde | 13 parafusos | Média | Tirado |
| "Jogo de chaves com 3 peças" sem fonte | kit buchas MLB5688134091 | Média | Corrigido: "100 buchas, 100 parafusos e 1 jogo de chaves." |
| "Conforme a etiqueta Newfix/da caixa Jomarca": a medida e a rosca já estão no título | 13 parafusos | Baixa | Referência tirada |
| "3000K"/"6500K" sem espaço | 40 painéis | Baixa | "3000 K", "6500 K" |
| "no kit" na pergunta | 13 | Baixa | Tirado ("Quantas caixinhas vêm?") |
| "Sim." seco no trilho DIN (Steck) e "Sim, a montagem é em trilho DIN." (Elitek) | 9 disjuntores Steck | Baixa | Padronizado com o texto da Elitek |

**Mantidos, conferidos ou fato geral**
- Diferença entre 3000 K e 6500 K: fato geral.
- Número de caixinhas: sai do título, 2 por conjunto.
- "Temos o 3,5 x 45 / 3,5 x 25 mm na loja": os dois anúncios existem.
- "As chaves não são isoladas. Desligue o disjuntor...": aviso de segurança no sentido conservador.
- Disjuntor: "consulte um eletricista": aviso de segurança.

## Alertas legais
- **Oferta:** o que está na foto vale como oferta (CDC, art. 30). Medida ou conteúdo errado é propaganda enganosa (CDC, art. 37) e gera devolução.
- **Segurança elétrica:** isolamento de ferramenta só entra com prova na embalagem.
- **Descrições publicadas:** as mesmas frases tiradas daqui continuam nas descrições desses anúncios. Corrigir as descrições é outra mudança, que precisa de aprovação própria.

## Atualização 12/12 (noite): nota fiscal confirmada
- O Paulo confirmou: **"Sim todo pedido sai com nota fiscal"**. A revisão do piloto (achado 1) pedia exatamente essa confirmação.
- A pergunta "Vem com nota fiscal?" volta com o texto único "Sim, todo pedido sai com nota fiscal.":
  - entra só nos anúncios **sem** a foto "GARANTIA E NOTA" de 10/12 (nos outros seria repetição);
  - fica sempre como a **última** resposta, para não tirar o lugar de uma dúvida do produto.
- Os textos com "original" e "Sim." seco **não** voltam: a resposta é sempre a padrão.

## Atualização 13/12: 2 pares inéditos (marketing:brand-review)
Com a nota fiscal de volta, 12 anúncios que antes ficavam de fora passaram a ter 2 respostas. Desses, 8 são disjuntores Steck com textos já revisados. Só 2 pares eram inéditos e passaram pela skill **marketing:brand-review**, com a ficha da API ao lado:

| Par | Anúncios | Decisão da skill | Motivo |
|---|---|---|---|
| "Vende por peso?" / "Não. O kit é por unidade, contado um a um: vem exatamente a quantidade escolhida." | 4 pregos 18x27 | **Reescrito:** "Não. É vendido por quantidade: este anúncio vem com N pregos." | "a quantidade escolhida": cada anúncio é um pacote fixo (regra já usada no lote). "Contado um a um" não tem prova. N vem da ficha (UNITS_PER_PACK): 20 (MLB5685297311), 50 (MLB5685333793), 100 (MLB5685308027), 200 (MLB5685308049) |
| "Quantas peças vêm?" / "1 sifão, 1 fita veda rosca, 1 chave 8 em 1 e 1 jogo de chaves com 3 peças." | Kit sifão H2 MLB5688149685 | **Tirado** (o anúncio fica sem imagem) | A ficha (MODEL "Kit H2 ... + chave 8 em 1") não mostra o jogo de chaves. É o mesmo caso do kit H1 |

Resultado: **160 imagens** (eram 161), 408 pares, 54 com a resposta de nota fiscal. Conferências refeitas: nota só em anúncio sem a foto de 10/12 e sempre por último; nenhum texto tirado voltou.

Observação fora da imagem (não mexi): os 4 anúncios de prego têm o mesmo título, sem a quantidade. O peso da embalagem na ficha não acompanha a quantidade: 20 un = 788 g, 50 un = 430 g, 100 un = 1.115 g, 200 un = 1.235 g.

## Precisa do Paulo (confere na caixa ou na embalagem)
1. **Kits sifão H1 (MLB5688149061) e H2 (MLB5688149685):** as 3 chaves vão na caixa? Os nossos registros dizem que sim, mas a ficha não confirma:
   - criação do kit (`entregas/combos-1112/H1` e `H2`): "jogo de 3 chaves";
   - mapa de custo (`refaz1212/match3.py`): "3 chaves 2,97 têm nota" nos 2 kits. O número da NF não está escrito ali.

   Se o Paulo confirmar, a resposta volta nos 2 kits. No H1 falta ainda: serve para quais tubos?
2. **Kit nível MLB5688134881:** quantas buchas e parafusos vêm? A fita é a 3M VHB 4910 de 12 mm x 5 m?
3. **Kit buchas MLB5688134091:** quantas chaves vêm no jogo?
4. **Painéis de embutir 18 W e 24 W:** qual é a medida do corte no forro?
5. **Fita 3M VHB 4910:** é para uso interno ou externo? Sai depois de colada?
6. **Alicate Emtop:** a embalagem diz isolado 1000 V?
