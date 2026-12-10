# Auditoria dos anúncios ativos no Mercado Livre (10/12/2026)

**Fonte:** API do ML, lida hoje. Anúncios ativos: `/users/{id}/items/search`. Cada anúncio: `/items/{id}` (título, fotos, garantia, frete), `/items/{id}/description` e `/item/{id}/performance` (nota de qualidade de 0 a 100 e objetivos pendentes).

**Dados completos:** planilha `anuncios_ativos_ml.csv`, uma linha por anúncio, com MLB, SKU, nota, fotos, descrição, garantia e pendências.

## 1. Números gerais
| Item | Resultado |
|---|---|
| Anúncios ativos | **251** (170 próprios + 81 de catálogo) |
| Nota média de qualidade do ML | **69,8** (mediana 66) |
| Faixas de nota | 2 abaixo de 50 · 122 entre 50 e 69 · 65 entre 70 e 84 · 27 entre 85 e 99 · **0 com 100** |
| Sem nota | 35, todos de catálogo |
| Anúncios com pelo menos 1 venda | 17 |

## 2. Garantia (o problema que você citou)
| Garantia no anúncio | Qtd |
|---|---|
| **Nenhuma** (o ML mostra "sem garantia") | **77** (35 próprios + 42 de catálogo) |
| Vendedor, 7 dias | 109 |
| Fábrica, 1 ano | 47 |
| Fábrica, 90 dias | 8 |
| Fábrica, 5 anos | 5 |
| Fábrica, 12 meses | 2 |
| Vendedor, 90 dias | 3 |

- **77 anúncios aparecem sem garantia.**
- Outros **109 mostram só 7 dias**. O Código de Defesa do Consumidor (art. 26) dá 30 dias para produto não durável e 90 dias para durável. Então 7 dias fica abaixo do prazo legal para produto durável.

## 3. Título
- **Os 251 anúncios têm `family_name`.** O ML não deixa trocar o título desses anúncios: ele recusou todas as tentativas anteriores (registrado no ESTADO.md em 29/11).
- Para trocar o título, é preciso **criar um anúncio novo e encerrar o antigo**. O anúncio antigo perde as vendas e as perguntas.
- 50 títulos têm mais de 60 caracteres (a maioria de catálogo, onde o título é do ML).

## 4. Fotos
| Item | Próprios (170) | Catálogo (81) |
|---|---|---|
| Menos de 6 fotos | **75** | 52 |
| Pelo menos 1 foto com menos de 500 px | 41 | 34 |

- Nos 81 anúncios de catálogo, as fotos e o título vêm do catálogo do ML. Nesses, nós não trocamos foto.

## 5. Descrição
| Item | Próprios (170) | Catálogo (81) |
|---|---|---|
| Descrição vazia | 1 | 78 |
| Descrição curta (menos de 800 caracteres) | **63** | 3 |

- No catálogo, a descrição exibida é a do produto do ML. A vazia é a nossa, que não aparece. **Isso é suposição, não verificado.**

## 6. Por que nenhum anúncio chega a 100: os objetivos que o ML cobra
| Objetivo pendente | Anúncios | Dá para fazer? |
|---|---|---|
| Anunciar em Premium | 209 | **Não**: você mandou ficar fora |
| Entrar em promoção | 189 | Possível, mas desconto reduz margem (decisão sua) |
| Frete grátis | 163 | **Não**: você mandou ficar fora |
| Vídeo curto (clip) | 148 | Sim, se houver vídeo de cada produto |
| Preço de atacado | 94 | **Não**: você mandou ficar fora |
| Homologação Anatel | 60 | Só com o número de homologação de cada produto (fabricante) |
| Mais fotos | 49 | Sim |
| Ficha técnica incompleta | 39 | Sim |
| Estoque baixo | 18 | Depende de comprar mais |
| Entrar no catálogo sugerido | 13 | Sim, analisando cada um |

**Conclusão:** com Premium, frete grátis e atacado fora, **nenhum anúncio chega a 100% dos objetivos do ML**. O ML pede esses 3 itens em 209, 163 e 94 anúncios. Dá para subir a nota com garantia, fotos, descrição, ficha técnica, vídeo e Anatel. Não consigo prometer um número final sem medir depois.

## 7. Frete grátis existente
- Os 45 anúncios com frete grátis custam todos **R$79 ou mais**. Nenhum abaixo disso tem frete grátis.
- Pela regra do ML, frete grátis é obrigatório a partir de R$79 no Mercado Envios. **Não reconferi essa regra na Ajuda hoje.**

## 8. Plano de correção (cada etapa com skill e com sua aprovação, como manda a regra)
| Etapa | O quê | Anúncios | Skill |
|---|---|---|---|
| A | Garantia: colocar nos 77 que não têm e subir os de 7 dias | 77 + 109 | não é texto; aplicação direta, depois da sua escolha de prazo |
| B | Descrição profissional | 64 próprios | ml-titulos-descricoes + product-description-generator |
| C | 6 fotos com quebra de objeção, gancho e CTA | 75 próprios com menos de 6 fotos (depois os demais) | amazon-listing-images + hooksmith |
| D | Ficha técnica completa | 39 | ml-titulos-descricoes (bloco ficha) |
| E | Anatel | 60 | precisa do número de homologação |
| F | Vídeo curto | 148 | precisa de vídeo de cada produto |
| G | Título (exige recriar o anúncio) | a decidir | ml-titulos-descricoes |

**Ordem sugerida:**
1. Garantia, que é rápido.
2. Os 17 anúncios que já vendem.
3. Os de nota mais baixa.
4. O restante, em lotes de 20, mostrando o resultado das skills antes de publicar cada lote.
