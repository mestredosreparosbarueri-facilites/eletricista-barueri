# Capas e fotos com a quantidade certa: avaliação pela skill (13/12/2026)

Nada foi publicado. Tudo abaixo é rascunho, que só sobe com o "sim" do Paulo.

## 1. Skills executadas e com qual texto

Foram feitas duas execuções da mesma skill de imagem, **amazon-listing-images** (Skill tool). Nenhum texto foi escrito ou mudado, então não houve skill de texto.

**Execução 1 (23 capas)**, com o texto:
> Avaliar 23 capas-rascunho (foto 1, 1200x1200) de anúncios próprios do Mercado Livre da Mestre dos Reparos. Regra do Paulo (13/12/2026): a capa de anúncio com mais de 1 unidade tem que mostrar a quantidade vendida (3 = 3, 5 = 5, 10 = 10). Hoje essas capas mostram 1 unidade. Nos 12 kits Radial, a capa também mostra a caixinha de DRYWALL (modelo errado), quando o kit leva a caixa 4x2 de embutir retangular Tramontina. Pranchas antes/depois em /home/user/eletricista-barueri/entregas/capas-quantidade-1312/prancha_A.jpg (11 anúncios de 1 produto: Unipega 3/5/10, caixa 4x2 25 un., adaptador Luster 3/5, sifão 5, engate 3, tomada externa 3, interruptor Ilumi 5, lâmpada 2) e prancha_B.jpg (12 kits Radial: n interruptores + n tomadas + 2n caixas 4x2 + 1 fita, n = 1/3/5/10). Como foi feito: foto REAL do produto tirada do nosso próprio anúncio (a caixa vem do MLB5626052633; as placas Radial são fotos do fabricante já usadas no anúncio), fundo removido com rembg e repetida N vezes em fundo branco. Sem texto, sem selo, sem imagem gerada por IA. Conferido por script: borda branca 255 nas 23; ocupação de 40% a 83%. Avaliar: (1) se cada capa mostra exatamente a quantidade vendida e se dá para contar no celular; (2) a conformidade da imagem principal (fundo branco, sem texto, representação fiel); (3) o tamanho do produto e o espaço vazio; (4) se a montagem com a mesma foto repetida engana o comprador; (5) o que mudar antes de subir. Não publicar nada.

**Execução 2 (52 fotos internas)**, com o texto:
> Avaliar 52 fotos internas refeitas (1200x1200) de anúncios próprios do Mercado Livre da Mestre dos Reparos (Barueri-SP), que vão junto com as 23 capas novas já avaliadas por esta skill. Regra do Paulo (13/12/2026): anúncio com mais de 1 unidade mostra a quantidade vendida (3 = 3, 5 = 5, 10 = 10). Nos 12 kits Radial, as fotos também mostravam a caixinha de DRYWALL (modelo errado); o kit leva a caixa 4x2 de embutir retangular Tramontina (a do nosso anúncio MLB5626052633, que o Paulo confirmou). Fotos refeitas: (a) 22 "TIRE SUAS DÚVIDAS" (foto 2), com a miniatura da capa nova; (b) 6 "QUANTAS VÊM?" (Caixa 4x2 25 un., adaptador Luster 5 e 3, sifão 5, tomada externa 3, lâmpada 2), com as N unidades no lugar de 1; (c) 12 "O QUE VEM NO KIT" (foto 3) e 12 "CAIXINHA 4x2" (foto 5) dos kits Radial, com a caixa retangular certa. TEXTO: nenhum texto mudou. Prova: rodando o mesmo gerador com a foto antiga, as 28 imagens (a) e (b) saem idênticas às publicadas (0,00% de pixels diferentes); nas (c), os textos são os mesmos do gerador de 11/12. Só a imagem do produto mudou: foto REAL do nosso próprio anúncio, fundo removido com rembg, repetida N vezes; sem imagem gerada por IA. Pranchas HOJE x NOVA: /home/user/eletricista-barueri/entregas/capas-quantidade-1312/prancha_final_A.jpg (11 anúncios de 1 produto) e prancha_final_B.jpg (12 kits Radial). Plano conferido pela API (só leitura): 23 anúncios ativos, sem variação; 75 trocas no total, na mesma posição de cada foto antiga; todas 1200x1200. Avaliar: (1) se cada foto mostra a quantidade e o modelo de caixa certos e bate com a capa; (2) se a miniatura do produto dentro da foto dá para ler no celular; (3) a Caixa 4x2 25 un. (MLB5626052633) fica sem nenhuma foto grande de 1 caixa (as outras são da embalagem): manter a capa antiga de 1 caixa como última foto (5 -> 6 fotos) ou não; (4) a lâmpada 2 un. (MLB5626078323): a capa e as fotos mostram 2 lâmpadas, cada uma com a sua caixa; não está verificado se o pacote sai em 2 caixas; a ficha diz 1 unidade (UNITS_PER_PACK 1, SALE_FORMAT Unidade), mas o título e a descrição dizem 2; (5) nas capas Radial de 10, a escala entre placa e caixinha é de montagem, não exata; (6) o que mudar antes de subir. Não publicar nada.

## 2. Fatos medidos (script `checagem_final.py`, resultado em `checagem_final.json`)

- **Arquivos:** os 75 arquivos que vão subir têm 1200 x 1200 px, são JPEG e pesam de 67 a 252 KB.
- **Capas:**
  - borda branca 255 nas 23;
  - o lado maior do conjunto ocupa 92% do quadro nas 23;
  - a área do retângulo ocupado vai de 53% a 83%, porque há espaço entre as unidades.
- **Plano pela API (só leitura, `plano.py`):**
  - os 23 anúncios estão ativos e sem variação;
  - cada foto nova entra na posição da antiga;
  - a simulação do envio (`subir_capas.py`, sem gravar nada) deu "igual ao plano" nos 23.
- **"TIRE SUAS DÚVIDAS" e "QUANTAS VÊM?"** (28 fotos):
  - O mesmo gerador, rodado com a foto antiga, reproduz a foto publicada com 0,00% de pixels diferentes.
  - Na versão nova, só mudou a área da imagem do produto: até a linha 570 na TIRE e até a 734 na QUANTAS, num quadro de 1200.
  - Exceção: no engate (MLB8069907944), a imagem nova é mais alta, e o texto da TIRE desceu um pouco. O texto é o mesmo e cabe inteiro (conferido na tela).
- **Radial "O QUE VEM NO KIT" e "CAIXINHA 4x2"** (24 fotos): só mudou o quadro da caixinha, nas coordenadas 620–870 x 320–561 e 265–934 x 240–800. O resto da foto é igual à versão de 11/12.

## 3. Avaliação da skill

Critérios da skill usados:
- capa ("Image 1: Hero Shot"):
  - fundo branco RGB 255;
  - produto em 85% do quadro;
  - sem texto, logo ou selo;
  - representação fiel ("accurate representation, without misleading elements");
- fotos internas: leitura no celular e consistência entre as fotos.

### Capas (execução 1)

| Pergunta | Resultado |
|---|---|
| (1) Quantidade vendida | Sim, nas 23: Unipega 3/5/10, 25 caixas, Luster 5/3, sifão 5, engate 3, tomada externa 3, Ilumi 5, lâmpada 2 e Radial n/n/2n/1 com n = 1/3/5/10. A de 10 foi conferida em tamanho real: 10 placas de interruptor duplo, 10 de tomada dupla, 20 caixinhas e 1 fita. Até 5 unidades, conta-se de relance. Com 10 e 25, a busca mostra uma grade cheia; a contagem exata se faz no zoom, e o número está no título. |
| (2) Conformidade | Fundo 255, sem texto, sem selo, foto real e sem IA. Os 12 Radial agora mostram a caixa 4x2 de embutir retangular, o modelo certo. Ressalva: lâmpada (item 4 abaixo). |
| (3) Tamanho e espaço vazio | Pelo lado maior (92%), passa do alvo de 85% da skill. Pela área, de 53% a 83%: é o preço de mostrar N peças separadas. A resolução de 1200 px passa do mínimo da skill (1000 px), mas fica abaixo dos 2000 px que ela recomenda para zoom. As fotos de origem não têm resolução para isso. |
| (4) Foto repetida engana? | Não, porque as unidades são iguais e a quantidade mostrada é a vendida. A skill prefere foto real das N peças juntas, então isso fica como melhoria futura, com foto tirada pelo Paulo. |

### Fotos internas (execução 2)

| Pergunta | Resultado |
|---|---|
| (1) Quantidade, modelo e capa | Batem. A miniatura da TIRE é a própria capa nova. A QUANTAS mostra as N peças junto com o número no texto. Nos Radial, as fotos 3 e 5 trazem a caixa retangular, a mesma da capa. |
| (2) Celular | A miniatura da TIRE (quadro cinza com o produto) ocupa de 21% a 45% da largura da foto: de 255 a 543 px de 1200, medido por script nas 22 fotos. Com 10 peças, cada uma fica pequena, e a quantidade se lê pelo texto ("Quantos vêm? 10 unidades"). A imagem só reforça. Isso segue a regra da skill de "uma mensagem por foto". |
| (3) Caixa 25 un. | **Manter** a capa antiga de 1 caixa como última foto (5 para 6 fotos, limite da categoria 12). Sem ela, o anúncio fica sem nenhuma foto grande de 1 caixa, só fotos da embalagem. A skill pede foto de detalhe e escala ("Feature Highlight & Scale Reference"). Não precisa subir arquivo: reaproveita a foto que já está no anúncio. |
| (4) Lâmpada 2 un. | **Segurar.** Não está verificado se as 2 lâmpadas saem em 2 caixas, e a ficha diz 1 unidade. Subir agora pode mostrar algo que o comprador não recebe, o que vai contra o critério da skill de "representação fiel". Depende do Paulo (seção 4). |
| (5) Escala placa x caixinha | É de montagem, não exata. A quantidade e o modelo estão certos. Ponto menor, que se resolve no futuro com foto real do kit montado. |
| (6) Mudar antes de subir | Só os itens (3) e (4). O resto está pronto. |

### Medir depois (passo 3 da skill)

Comparar visitas e vendas de cada anúncio 14 dias antes e 14 dias depois da troca, pela API do ML. Não há promessa de resultado.

## 4. O que depende do Paulo

1. **Aprovação** para subir 22 anúncios (72 fotos novas). A lâmpada fica de fora.
2. **Lâmpada MLB5626078323:**
   - O anúncio vende 2 lâmpadas? (A ficha diz 1; o título e a descrição dizem 2.)
   - Elas vão em 2 caixas, uma por lâmpada?
   - Não há nota de compra dela, então o custo é desconhecido.
3. **Caixa 25 un.:** pode manter a capa antiga de 1 caixa como 6ª foto?

## 5. O que não entra neste lote (e por quê)

- **7 kits mistos:** F2, F3, F4, F5, Q2, Q3 e KIT-RADIAL-4X2.
  - Faltam fotos reais do pacote de abraçadeira de cada tamanho; para 200x2,5, 200x3,5 e 280 só existe abraçadeira solta ou maço.
  - Falta conferir a composição do KIT-RADIAL-4X2.
  - Nos Q1 e Q3, a fita da capa é branca e a descrição diz preta.
- **26 anúncios a granel** (parafusos, pregos, buchas, abraçadeiras): não temos foto de 1 peça solta. Precisa de foto real das N unidades.
- **15 anúncios de catálogo:** a foto é a da página de catálogo do ML. Não mexi e não testei trocar.

## 6. Como subir (só depois do "sim")

```
python3 -I subir_capas.py                  # simula, não grava
python3 -I subir_capas.py --subir todos    # sobe os 22 (a lâmpada fica de fora)
python3 -I subir_capas.py --desfazer MLB…  # volta as fotos de antes (backup no log)
```
