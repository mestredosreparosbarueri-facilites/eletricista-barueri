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

## Publicação no Mercado Livre (13/12, com o "publicar" do Paulo)
- **165 anúncios** receberam a imagem "Tire suas dúvidas" como **2ª foto** (a capa não mudou). Conferência pela API depois da subida: os 165 estão ativos, e cada um tem **exatamente 1** imagem nova, na 2ª posição.
- Backup da lista de fotos de antes de cada anúncio: `subir_log.json`. Para desfazer: `subir_duvidas.py --desfazer MLB...`.
- MLB5372140791 e MLB8135338370 são o mesmo produto no ML (MLBU5484828800) e dividem as fotos. A imagem entrou 2 vezes; a duplicada foi retirada e ficou uma só.
- MLB8102751578: o ML respondeu erro 500, mas a API mostrou a lista de fotos certa.

## Dúvidas resolvidas com registros e navegação (13/12, revisadas pela marketing:brand-review)
| Dúvida | Fonte | Resultado |
|---|---|---|
| Kits sifão H1 e H2 levam as 3 chaves? | Fotos já publicadas nos 2 anúncios ("+ 1 JOGO DE CHAVES (3 PEÇAS)"; "3 CHAVES PHILLIPS"), descrição, registro de criação, mapa de custo | Resposta voltou nos 2 |
| Kit nível: quantas buchas e parafusos? Qual fita? | Composição por NF 1064948 (50 + 50) e NF 1071177 ("FITA DUP.FACE TRANSP 3M VHB 12X 5M") | "50 buchas e 50 parafusos, 1 para cada." e "Fita dupla face 3M VHB transparente, 12 mm x 5 m." (sem "original" e sem "4910") |
| Kits bucha 50 e 20 | Ficha UNITS_PER_PACK e NF 1064948 | Quantidade da ficha; drywall e medida do parafuso com o texto já aprovado no MLB8102798902 ("Phillips" saiu: não está na nota) |

## Ainda sem fonte (ficam fora da imagem)
1. **Fita 3M VHB MLB5634385185:** uso externo e se dá para tirar. A busca na web pelo código de barras 7891040364183 não achou a página do produto.
2. **Kit H1:** a 3ª foto publicada diz "Saída para DN 38, 40, 48, 50"; não há fonte para essas medidas.
3. **Painéis de embutir 18 W e 24 W:** medida do corte no forro.
4. **Luminária 24 W MLB5372106907:** voltagem.
5. **Alicates Emtop:** as notas de compra dizem "ALIC PVC UNIVERSAL EMTOP 8" (NF 1049854) e "ALIC CORTE LAT.PVC 6 EMTOP" (NF 1071177), sem 1000 V.
   - O universal MLB5556546475 tem MAX_SUPPORTED_VOLTAGE=1000V na ficha.
   - O de corte MLB7991620812 (pausado) diz "Isolado 1000v" no título, e o pedido 2000019992572604 é dele.
