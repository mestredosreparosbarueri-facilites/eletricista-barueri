# Skill 3: amazon-listing-images (executada pela Skill tool em 10/12/2026)

**O que foi passado para a skill:** plano de fotos para Mercado Livre e Shopee de 5 produtos vendidos em kits de 20/50/100/200 peças:
- MDR9087: drywall 3,5x45, ponta broca
- MDR9088: drywall 3,5x25, ponta agulha
- MDR9089: sextavado 1/4x2
- MDR9090: sextavado 1/4x2.1/2
- MDR9091: prego 18x27

**Fotos de origem (21, tiradas pelo Paulo):** `entregas/parafusos-1012/src/`.

**Objeções que as fotos precisam responder:** quantas peças vêm, medida, tipo de ponta, rosca em polegada ou métrica, se vem porca, se é vendido por peso, se vem nota fiscal.

Adaptação: a saída da skill segue o formato dela, sem a parte de ROI, custos e cronograma em semanas. Não há dado real para preencher essa parte, e inventar número é proibido.

---

## Plano de imagens (Amazon Listing Images Strategy Plan)

**Produto:** parafusos e prego fracionados em kit.
**Categoria:** ML MLB235592 (Parafusos) e Shopee.
**Público:** quem faz serviço pequeno e não quer comprar a caixa fechada de 1000 ou 200 peças, ou o pacote de 1 kg. Exemplos: instalador de drywall/gesso, marceneiro, serralheiro, quem faz manutenção.
**Objetivo:** conversão. O comprador precisa ter certeza de que é a medida certa e de quantas peças recebe.

### Perfil do comprador (o que ele confere antes de comprar)
- Medida exata: diâmetro x comprimento.
- Tipo de ponta (broca ou agulha).
- Rosca polegada (UNC) ou métrica.
- Quantas peças vêm.
- Se vem porca ou arruela.
- Se é a marca da etiqueta.
- Se vem nota.
- **Celular:** a maioria vê no celular. Por isso, texto grande e uma mensagem por imagem.
- **Ponto fraco das fotos atuais:**
  - Todas mostram 11 peças, nenhuma mostra o kit real de 20/50/100/200.
  - Nenhuma tem régua.
  - As etiquetas mostram a quantidade da caixa de origem (1000 pc, 200 pc, 1 kg). O comprador pode achar que recebe a caixa inteira.

### Sequência das imagens (igual para os 5 produtos)

| # | Imagem | Foto-base | Texto na imagem | Objeção que quebra |
|---|---|---|---|---|
| 1 | **Principal** | peças recortadas da foto "-b" (horizontal) ou "-a" (vertical), fundo branco puro | **nenhum** (regra da foto principal) | reconhecer o produto na busca |
| 2 | **Quantidade do kit** | mesma peça recortada | "KIT COM 20 / 50 / 100 / 200 PEÇAS" (uma versão por variação) + rodapé "Foto ilustrativa: quantidade conforme o kit escolhido" | quantas peças vêm |
| 3 | **Medida** | etiqueta da caixa em close (foto "-etiqueta"; prego: "pr-ean") | medida exatamente como está na etiqueta | é a medida certa? |
| 4 | **Ponta / rosca** | recorte ampliado da ponta (foto "-a"/"-b") | Drywall 45: "PONTA BROCA". Drywall 25: "PONTA AGULHA". Sextavados: "ROSCA UNC (POLEGADA) • ROSCA INTEIRA". Prego: "18x27 = 2.1/2 x 10" | ponta broca ou agulha; polegada ou métrica |
| 5 | **Cabeça** | foto "-cabeca" (recortar o lençol do fundo) | Drywall: "CABEÇA TROMBETA • FENDA PHILLIPS". Sextavado: "CABEÇA SEXTAVADA • MARCA NEWFIX GRAVADA". Prego: "PREGO COM CABEÇA" | qual chave/bit usar; marca de verdade |
| 6 | **O que vem / o que não vem** | peça recortada + texto | "VEM: N parafusos (ou pregos)". "NÃO VEM: porca, arruela, bucha, caixa original". Rodapé: "Enviado com nota fiscal" | vem porca? vem nota? |
| 7 | **Procedência (embalagem de origem)** | etiqueta inteira com EAN | "TIRADO DA EMBALAGEM ORIGINAL [MARCA]". Rodapé: "Vendido fracionado • você recebe o kit escolhido". Prego: "vendido por quantidade, não por peso" | é original? vende por peso? |

### Conferência por produto (só dados da etiqueta e da NF)

| Produto | Texto da imagem 3 (da etiqueta) | Imagem 4 | Imagem 5 | Fonte |
|---|---|---|---|---|
| 3,5x45 Jomarca | "3,5 x 45 • fosfatizado" | PONTA BROCA | trombeta Phillips | etiqueta "PAR FER TROMB PHS JWLL FOSFATIZADO PTA BROCA 3,5X45" |
| 3,5x25 Jomarca | "3,5 x 25 • fosfatizado" | PONTA AGULHA | trombeta Phillips | etiqueta "3,5X25 … FOSFATIZADO" + NF "AGULHA 35X25" |
| Sext 1/4x2 Newfix | "1/4 x 2 • sextavado UNC R.I • zincado" | ROSCA UNC (polegada) • rosca inteira | NEWFIX gravado | etiqueta "SEXT-FIX 1/4 X 2 SEXTAVADO UNC R.I ZINCADO" |
| Sext 1/4x2.1/2 Newfix | "1/4 x 2.1/2 • sextavado UNC R.I • zincado" | idem | idem | etiqueta "SEXT-FIX 1/4 X 2.1/2 …" |
| Prego 18x27 | "18 x 27 (2.1/2 x 10) • com cabeça" | — (no lugar dela: "18x27 = 2.1/2 x 10") | cabeça | etiqueta Pregofix e NF |

**Proibido na imagem** (não tem fonte): peso por peça, resistência, "aço temperado", uso recomendado pelo fabricante, garantia, selo ou certificação.

### Estratégia mobile e design
- Faixa amarela no topo com o título em letra grossa, mesma identidade das fotos do Aplicador Durax.
- Faixa preta no rodapé.
- Uma mensagem por imagem.
- Fonte Inter Bold, título com 56 px ou mais em 1200x1200.
- Contraste preto no amarelo e branco no preto.
- Imagem 1 sem nenhum elemento gráfico.

### Concorrência (análise visual)
Não feita: nenhum anúncio concorrente foi aberto nesta execução. **DADO AUSENTE.** O plano se baseia só nas objeções listadas e nas fotos reais.

### Testes A/B (depois de publicar)
1. Imagem 1, peças na horizontal (foto "-b") x na vertical (foto "-a"). Medir visitas e conversão no ML por 14 dias cada.
2. Imagem 2 como segunda foto x imagem 3 como segunda foto.

Sem meta numérica: não há histórico de conversão destes anúncios.

### Conformidade técnica
- [ ] 1200x1200 px, JPG, sRGB.
- [ ] Principal: fundo branco puro (RGB 255,255,255), produto ocupando cerca de 85%, sem texto, logo ou marca d'água.
- [ ] Nada que não seja o produto real (sem IA para o produto).
- [ ] Quantidade mostrada nunca maior que a do kit sem o aviso "foto ilustrativa".
- [ ] Etiqueta da caixa de origem sempre com o aviso "vendido fracionado". A etiqueta mostra 1000 pc / 200 pc / 1 kg.
- [ ] Regras de foto do ML e da Shopee: conferir na Ajuda de cada marketplace antes de publicar. Não reconferi nesta sessão.

### O que dá para fazer com as fotos atuais
**Imagens 1 a 7 de todos os 5 produtos** saem como rascunho, com recorte (rembg) e composição em 1200x1200.

**Limitações:**
- Imagem 2 com 11 peças e o aviso "foto ilustrativa".
- Algumas fotos de cabeça têm lençol estampado no fundo; vou recortar.
- As fotos do prego estão em fundo cinza azulado; vou recortar.

### Fotos novas para pedir ao Paulo (melhoram muito; não bloqueiam o rascunho)
1. **Kit real contado** (20, 50, 100 e 200), espalhado sobre papel branco ou no saquinho de envio. É a prova de quantidade e substitui o "foto ilustrativa". **Prioridade alta.**
2. **Uma peça ao lado de régua ou trena** (de cada produto). Prova a medida sem depender só da etiqueta.
3. **Embalagem de envio** (saquinho com etiqueta do kit). Opcional.

---
Resultado da skill acima. Próximo passo: montar os rascunhos em `entregas/parafusos-1012/fotos/` e mostrar ao Paulo para aprovação. Nada é publicado antes do "sim" dele.
