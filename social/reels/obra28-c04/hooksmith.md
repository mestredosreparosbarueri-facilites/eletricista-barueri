# Vídeo 4: hooksmith (audit + generate), 30/11

Material: VID-20261126-WA0128 (17,7 s, 478x850). Fala (faster-whisper, modelo small, pt): "A porta aqui, duas de mão, ficou maravilhosa. Ficou linda. É branco acetinado. Olha que bonito. Olha que bonito. Lá fora eu também já dei um fundo, mas eu preciso de outra tinta para amanhã."
Imagem: 0–6 s face lisa, câmera tremida; 7–16 s porta com relevo geométrico (X/triângulos), branca, com puxador; 17 s piso.
HOOKS.md: não existe (load-context.mjs: hasHooks false). Contexto tirado do pedido e do material.

## Audit do conceito da fila: "A porta ficou assim depois da pintura"
Score: 19/50, fraco
| Categoria | Nota | Por quê |
|---|---:|---|
| Clareza no 1º segundo | 4/8 | o 1º quadro do vídeo bruto é a face lisa e tremida: o texto promete "assim" e a imagem não mostra nada |
| Loop aberto | 3/10 | entrega a resposta no texto ("ficou assim"); não sobra pergunta |
| Especificidade do público | 1/7 | não chama ninguém (quem vai pintar porta? quem tem porta com relevo?) |
| Risco e urgência | 1/7 | nenhum motivo para ver agora |
| Rehook e retenção | 2/8 | não define rehook; a fala repete "olha que bonito" |
| Texto + visual | 3/5 | texto e fala dizem a mesma coisa (pintura ficou bonita) |
| Payoff | 5/5 | verdadeiro: a porta pintada aparece e a fala confirma "duas de mão", "branco acetinado" |
Vazamentos: abre no trecho mais fraco (face lisa tremida); texto e fala fazem o mesmo trabalho; fim com fala interna ("preciso de outra tinta para amanhã") que não interessa ao cliente.

## Generate

### Opção 1: "Porta com relevo" (identificação + loop aberto) ESCOLHIDA
Spoken hook: áudio real "A porta aqui, duas de mão, ficou maravilhosa."
On-screen text: "Vai pintar porta com relevo?" e depois "Olha como fica no branco acetinado"
Hook job: identificação
Viewer: quem tem (ou vai pôr) porta com relevo/almofada e está escolhendo cor e acabamento
Open loop: como fica uma porta com relevo inteira de branco acetinado
Withheld answer: a porta inteira só aparece de frente em ~11–12 s
Rehook: (~3 s) corte do close inclinado para a diagonal do relevo + fala real "É branco acetinado."
Visual anchor: closes do relevo (8–10 s) -> porta inteira com puxador (11–12 s)
Value tease path:
- Beat 1: close do relevo + "duas de mão" (quantas demãos) -> como fica de longe?
- Beat 2: "É branco acetinado" (qual acabamento) -> e a porta inteira?
- Beat 3: "Olha que bonito" + abertura para a porta inteira
Payoff: porta inteira na tela com "Duas demãos. Branco acetinado."
Why it holds attention: chama quem vai escolher a pintura da porta e segura a porta inteira até o fim.

### Opção 2: "Duas demãos" (demo bridge)
On-screen text: "Duas demãos de branco acetinado nesta porta"
Spoken: "Olha que bonito."
Fraca no público: diz o que foi feito, mas não chama ninguém; o loop é só "como ficou".

### Opção 3: "Branco não é sem graça" (quebra de crença)
On-screen text: "Porta branca sem graça? Olha o relevo"
Risco: "sem graça" é opinião, não está no material; pode soar como ataque a quem gosta de porta branca lisa. Descartada pelas regras "never attack the viewer" e "sem prova".

### Opção 4: "Antes de escolher a tinta" (risco)
On-screen text: "Antes de escolher a tinta da porta, veja o acetinado"
Empurra uma comparação (acetinado x fosco/brilho) que o vídeo NÃO mostra. Payoff sem prova. Descartada.

Escolha: Opção 1. Usa só o que está no vídeo (porta com relevo, "duas de mão", "branco acetinado"), chama um público concreto e guarda a porta inteira para o fim.
Corte obrigatório: tirar "Lá fora eu também já dei um fundo, mas eu preciso de outra tinta para amanhã" (fala interna).
Ponto não verificado: se a face lisa (0–6 s) é a mesma porta. Por isso a abertura usa só a imagem do relevo (7–16 s) com o áudio de 0–6 s por cima; a fala diz "a porta aqui" e o vídeo mostra a porta com relevo logo em seguida, sem corte (suposição de que é a mesma porta: não verificado).
