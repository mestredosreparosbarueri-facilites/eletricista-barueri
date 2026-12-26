# hooksmith — vídeo 7 (05/12/2026, Skill tool: hooksmith audit + generate)
HOOKS.md: não existe; contexto do pedido + fala real (faster-whisper, scratchpad/obra28/transcricao.json).
Fatos usáveis (fala): clínica de dentista em reforma; "onde ficavam as cadeiras da dentista... foi tudo tirado para assentar os novos pisos em cima"; "colocamos tomadas novas, passamos a infra de ar-condicionado, o cabo de energia, o quadro"; "buracos para o plafon"; "achou vazamento, já tirou vazamento"; "era uma rachadura, passaram a massa"; "aqui é uma cozinha... vai virar um escritório, já tiraram tudo, pia, torneira, já fecharam, já passaram massa"; "quatro pessoal pintura... dois de elétrica pra poder terminar".
NÃO usar: nome/endereço do cliente, prazo, metragem, marca de piso/tinta, "equipe inteira" (fala diz 4 pintura + 2 elétrica, só desse dia).

## AUDIT — conceito da fila: "Equipe inteira na obra da clínica"
## Score: 17/50 - weak
### Biggest leaks
- Não diz por que alguém de fora se importaria: mostra a empresa, não o problema do espectador.
- Nenhum loop: "equipe na obra" já está entregue no texto.
- "Equipe inteira" não é sustentado pela fala (6 pessoas naquele dia).
| Categoria | Nota | Obs |
|---|---:|---|
| First-second clarity | 4/8 | entende "obra", não entende o que tem de diferente |
| Open loop strength | 1/10 | nada pendente |
| Viewer specificity | 1/7 | ninguém é chamado |
| Stakes and urgency | 1/7 | nenhum |
| Rehook and retention path | 4/8 | troca de cômodo ajuda, sem marcação |
| Visual/text hook stack | 3/5 | texto repete a imagem |
| Payoff integrity | 3/5 | real, mas fraco |

## GENERATE
### Opção 1: O chão do dentista (open loop + demo bridge)  ← ESCOLHIDA
Spoken hook (áudio original): "onde ficavam as cadeiras da dentista"
On-screen text: "Aqui ficava a cadeira do dentista. E agora?"
Hook job: open loop
Viewer: quem tem sala comercial/consultório para reformar ou trocar de uso
Open loop: o que se faz com o chão marcado onde a cadeira era chumbada?
Withheld answer: tudo foi tirado para assentar o piso novo em cima (fala real)
Rehook (~4 s): "E a cozinha vai virar escritório" (fala real)
Visual anchor: buraco no piso → tomada nova → buraco do plafon → cozinha vazia → pintor
Value tease path:
- Beat 1: cadeira saiu, piso vai por cima → e a parte elétrica?
- Beat 2: tomadas novas, infra de ar-condicionado, quadro → e o resto?
- Beat 3: cozinha vira escritório; 4 de pintura + 2 de elétrica naquele dia
Payoff: "Consultório virando escritório: piso, elétrica e pintura juntos"
Why it holds attention: a marca estranha no chão gera a pergunta, e a fala real responde no meio e abre a próxima troca.

### Opção 2: Reforma comercial (self-identification)
Texto: "Vai mudar o uso de uma sala comercial? Olha a ordem" — bom, mas "ordem" sugere método que a fala não explica passo a passo.

### Opção 3: Cozinha vira escritório (belief break)
Texto: "Essa cozinha vai virar escritório" — forte, mas a cozinha vazia aparece só no fim do material (3:00+).

Escolha: Opção 1 (imagem forte logo no 1º segundo, tudo sustentado pela fala).
