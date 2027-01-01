# F0: orçamento de chamadas × limites da Cloudflare

Data: 20/12/2026. Todos os números abaixo marcados como **estimativa** são cálculo meu, não medição.

## 1. Tamanho da conta (medido pela API em 20/12/2026)

| Item | Valor | Fonte |
|---|---|---|
| Anúncios ativos | 304 | `/users/{U}/items/search?status=active` (paging.total) |
| Anúncios no sistema de Ads | 789, dos quais 353 de catálogo | `/advertising/.../ads/search` (paging.total) |
| Domínios distintos | 46 | dos anúncios ativos |
| Anúncios com sugestão de preço | 210 | `/suggestions/user/{U}/items` |
| Campanhas de Ads | 28 | `/advertising/.../campaigns/search` |

## 2. Chamadas por dia (estimativa)

Sem multiget, cada anúncio custa 1 chamada por endpoint.

| Coleta | Frequência | Chamadas/dia |
|---|---|---|
| `/items/{id}` | diária | 304 |
| visitas por anúncio | diária | 304 |
| `/item/{id}/performance` | diária | 304 |
| `price_to_win` | diária, só anúncios de catálogo (número exato DADO AUSENTE; teto 304) | até 304 |
| sugestões: 1 lista + detalhes | diária | 211 |
| `listing_prices` e `shipping_options/free` | semanal, ou quando o preço muda | ~87 (608 ÷ 7) |
| `/reviews/item/{id}` | semanal | ~43 |
| trends + highlights por categoria (46) | diária | 92 |
| pedidos, reclamações, reputação, lista de anúncios | diária | ~15 |
| Ads: campanhas + ads/search (789 ÷ 100 por página, limite por página **não verificado**) | diária | ~12 |
| OAuth refresh (token de 6 h) | 4×/dia | 4 |
| **Total** | | **~1.400 a 1.700** |

Se tudo for diário, sem cache: ~2.500/dia.

## 3. Limites da Cloudflare (fontes oficiais, data da página)

| Limite | Free | Paid (US$ 5/mês mínimo) |
|---|---|---|
| Requisições | 100 mil/dia | ilimitado (10 milhões incluídos) |
| CPU por invocação | **10 ms** | até 5 min (padrão 30 s) |
| Subrequests (fetch) por invocação | **50** | 10.000 |
| Tempo de parede do Cron | 15 min | 15 min |
| Cron triggers por conta | 5 | 1.000 |
| D1: tamanho do banco | 500 MB | 10 GB |
| D1: queries por invocação | 50 | 1.000 |
| D1: linhas lidas | 5 milhões/dia | 25 bilhões/mês |
| D1: linhas gravadas | 100 mil/dia | 50 milhões/mês |
| Secrets por Worker | 64 (5 KB cada) | 128 |

Fontes:

- developers.cloudflare.com/workers/platform/limits/ (atualizada em 17/12/2026)
- developers.cloudflare.com/workers/platform/pricing/ (08/12/2026)
- developers.cloudflare.com/d1/platform/limits/ (30/11/2026)
- developers.cloudflare.com/workers/configuration/secrets/ (16/12/2026)
- developers.cloudflare.com/workers/configuration/cron-triggers/ (16/12/2026)

## 4. Conta

**Plano Free**

- Com 50 subrequests por invocação, a coleta precisa ser fatiada. São ~1.700 chamadas ÷ 45 (deixando folga) = ~38 lotes.
- O limite de 5 cron triggers é de *expressões*, não de execuções. Uma expressão `*/10 * * * *` roda 144 vezes por dia: 144 × 45 = ~6.500 chamadas/dia de capacidade. Cabe. A fila de lotes fica numa tabela D1 (cursor).
- D1 grava ~2.000 linhas/dia (304 anúncios × ~6 tabelas) contra o limite de 100 mil. Cabe.
- Banco: guardando só campos já extraídos (~200 bytes por linha), dá ~150 MB/ano (**estimativa**). Guardando o JSON bruto, passaria de 500 MB em menos de 1 ano. Por isso: não guardar JSON bruto.
- **Risco principal: CPU de 10 ms.** Ler 45 respostas JSON de anúncio pode passar de 10 ms. O tempo esperando o ML não conta como CPU, mas o parse conta. **Não medido.** Vai ser medido na F1 com `wrangler dev`, e o tamanho do lote é ajustado (ex.: 10 por invocação).

**Plano Paid (US$ 5/mês)**

- Elimina os riscos de CPU e de subrequests: a coleta inteira cabe em 1 invocação por dia.
- **Precisa da aprovação do Paulo** (regra 5). Não contratei nada.

**Recomendação (suposição, não verificado):** começar a F1 no Free, com lote ajustável. Só pedir o Paid se a medição de CPU falhar.

## 5. Bloqueio de escrita (regra 1)

Na F1, o cliente HTTP do ML vai recusar todo método diferente de GET para `api.mercadolibre.com`. A única exceção é `POST /oauth/token`. Um teste Vitest vai provar a recusa para POST, PUT, PATCH e DELETE em `/items`, `/seller-promotions` e `/advertising`.
