# Vídeo 4: impeccable (critique), 30/11

⚠️ DEGRADED: single-context (tarefa agendada; subagentes não usados). Assessment A feita por mim sobre os quadros renderizados; Assessment B = detector da skill.
Setup: `impeccable context` rodou: sem PRODUCT.md/DESIGN.md; visual existente = sistema do Vídeo 3. craft-floor lida antes de editar.

## Assessment B (detector)
`impeccable detect --json index.html` → [] (0 achados). Escopo: só o HTML da composição; o detector não julga layout nem o vídeo por baixo.
Complemento: `hyperframes check` (contraste 0, layout 0 depois das correções; 1 aviso de lint: 10 elementos num arquivo só, igual ao Vídeo 3).

## Assessment A (quadros 0,0 / 1,8 / 2,6 / 4,4 / 5,5 / 6,6 / 8,0 / 9,0 / 10,3 s)
Problemas achados no 1º render e corrigidos:
1. Legenda em y=1080 caía em cima do miolo do relevo (o assunto do vídeo). → descida para y=1150, a mais baixa sem sair da área segura de Reels/Shorts/TikTok (check de layout com 0 aviso).
2. Legenda de 2 linhas ("duas demãos, ficou maravilhosa.") saía da área segura de Reels/Shorts. → dividida em 2 legendas de 1 linha.
3. Quadro final congelado na borda da porta com gesso, não na porta inteira. → congelado na porta inteira (bruto 11,8 s) com aproximação lenta 100→105% (sem tela parada).
4. Assinatura pequena (52 px) e curta (1,2 s). → 64 px por 2,0 s.

Mantido (do sistema do Vídeo 3): IBM Plex Sans Condensed 700 própria (não fonte do sistema); bloco amarelo sólido, texto preto, sem sombra/brilho; fala branca com contorno preto sem tarja; sem emoji e sem CAIXA ALTA.
Contraste: preto sobre #ffd400 > 10:1. Fala branca sobre porta branca: legível só por causa do contorno preto de 10 px (conferido nos quadros 4,4 e 6,6).
Especificidade: o texto só fala da porta, das demãos e do acabamento que estão no vídeo; nada genérico de "transformação".
Ponto fraco que permanece: bruto 478x850 ampliado, então a imagem fica mole; plano de 3,8–4,8 s é o mais desfocado.
Mudança de texto em relação à hooksmith: a 2ª tela virou "Olha como fica." (sem "no branco acetinado") para não repetir a legenda "É branco acetinado." que entra em seguida (regra da hooksmith: texto e fala fazem trabalhos diferentes).
