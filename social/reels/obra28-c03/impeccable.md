# Vídeo 3: impeccable (critique do texto na tela), 29/11
Contexto: `impeccable context` rodou (não existe PRODUCT.md, há visual existente no site).

## Crítica do padrão antigo (Vídeo 2)
- Fonte do sistema (DejaVu Sans Bold) como voz de destaque: a craft-floor da skill PROÍBE isso ("closest installed font is a failure").
- Tarja preta semitransparente em todo texto: gancho, legenda e assinatura ficam todos iguais, sem hierarquia.
- Tudo centralizado no alto e do mesmo tamanho: o gancho não se destaca das legendas.
- Texto branco sobre parede branca/cinza: depende da tarja para ter contraste.

## Direção definida
- Fonte: IBM Plex Sans Condensed 700 (baixada pela `impeccable font-fetch`). Condensada, larga em peso, cabe frase longa em 1080 px.
- GANCHO: texto preto sobre bloco amarelo sólido (cor da marca), alinhado à esquerda (x=96), ~92 px, no terço de cima (y 260–520, abaixo dos 120 px de topo). Bloco por linha, sem cantos arredondados, sem sombra.
- FALA DA EQUIPE (legenda): branco com contorno escuro, sem tarja, ~64 px, na faixa y 1250–1500 (acima dos 320 px de base). Entra palavra a palavra, no tempo da fala real (faster-whisper).
- ASSINATURA no fim: "Mestre dos Reparos" pequeno, amarelo sobre preto sólido.
- Contraste: preto sobre amarelo > 10:1; branco com contorno de 6 px sobre imagem clara ≥ 4,5:1 no contorno.
- Evitar: emoji, CAIXA ALTA em tudo, brilho/glow, tarja semitransparente, texto centralizado em todos os quadros e animação "pulando" em tudo.
