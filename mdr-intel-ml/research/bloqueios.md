# Bloqueios (403) — corpo completo da resposta e escopos do token

Data dos testes: 20/12/2026 (horário UTC de cada chamada abaixo). Token do vendedor 3345968017, renovado às 19:16 UTC.

## Escopos do token (campo `scope` da resposta de `POST /oauth/token`)

```
offline_access read write
urn:global:admin:info:/read-only        urn:global:admin:info:/read-write
urn:global:admin:oauth:/read-only       urn:global:admin:oauth:/read-write
urn:global:admin:users:/read-only       urn:global:admin:users:/read-write
urn:ml:all:comunication:/read-write     urn:ml:all:publish-sync:/read-write
urn:ml:mktp:ads:/read-write             urn:ml:mktp:comunication:/read-write
urn:ml:mktp:invoices:/read-write        urn:ml:mktp:metrics:/read-only
urn:ml:mktp:offers:/read-write          urn:ml:mktp:orders-shipments:/read-write
urn:ml:mktp:publish-sync:/read-write
```

Observação: `metrics` (Métricas do negócio) é o **único** escopo de negócio que está só em leitura (`read-only`). Todos os outros estão em leitura e escrita.

## Resultado por endpoint

| Hora (UTC) | Endpoint | HTTP | Corpo completo |
|---|---|---|---|
| 19:16:33 | `GET /sites/MLB/search?category=MLB30208&limit=2` | 403 | `{"message":"forbidden","error":"forbidden","status":403,"cause":[]}` |
| 19:16:34 | `GET /sites/MLB/search?q=disjuntor&limit=2` | 403 | `{"message":"forbidden","error":"forbidden","status":403,"cause":[]}` |
| 19:16:34 | `GET /products/MLB22834019/items?limit=3` | 403 | `{"blocked_by":"PolicyAgent","code":"PA_UNAUTHORIZED_RESULT_FROM_POLICIES","status":403,"message":"At least one policy returned UNAUTHORIZED."}` |
| 19:18:43 | `GET /products/MLB66383530/items` | 403 | igual à linha acima (PolicyAgent) |
| 19:16:34 | `GET /items?ids=MLB5634712157,MLB8079285964` | 403 | `{"message":"Resource deprecated - client no longer allowed to consume this resource","error":"ResourceDeprecated","status":403}` |
| 19:16:34 | `GET /items?ids=...&attributes=id,price,seller_id` | 403 | igual (ResourceDeprecated) |
| 19:16:34 | `GET /marketplace/benchmarks/items/MLB5634712157/details` | 403 | `{"message":"Invalid caller.id","error":"forbidden","status":403,"cause":[]}` |
| 19:18:43 | `GET /items/MLB4700283122` (anúncio de **outro** vendedor, do top 20) | 403 | `{"message":"Access to the requested resource is forbidden","error":"access_denied","status":403,"cause":null}` |
| 19:18:43 | `GET /items/bulk?ids=MLB4700283122` | 200, mas o item veio 403 | `[{"id":"MLB4700283122","status_code":403,"error":{"message":"Access to the requested resource is forbidden"}}]` |
| 19:18:36 | `GET /user-products/MLBU3478039710` (de outro vendedor) | 403 | `{"error":"forbidden","message":"caller is not allowed to access this user product","status":403}` |

Para comparar, o que funcionou com o mesmo token:

| Hora (UTC) | Endpoint | HTTP | Observação |
|---|---|---|---|
| 19:17:04 | `GET /items/bulk?ids=<nossos itens>&attributes=body.…` | 200 | Substituto oficial do multiget. Só devolve anúncios **nossos**. |
| 19:17:05 | `GET /users/bulk?ids=3345968017` | 200 | |
| 19:19:06 | `GET /products/MLB22834019` | 200 | `buy_box_winner: null` |
| 19:17–19:22 | `GET /products/{id}` dos produtos do top 20 | 200 em 445, 404 em 9 | `buy_box_winner` veio **null em todos** |

## Qual permissão funcional falta

Só um bloqueio tem a mensagem "policy UNAUTHORIZED": `/products/{id}/items` (PolicyAgent).

**O que a documentação diz.** Fonte: developers.mercadolivre.com.br/pt_br/api-docs-pt-br/permissoes-funcionais, lida via Context7 em 20/12/2026. Esse erro significa falta de permissão funcional, e a solução é "habilitar a Permissão funcional associada, ativando os escopos de leitura e escritura". A documentação **não diz qual** permissão cobre `/products/{id}/items`.

**Candidata (suposição, não verificado): Métricas do negócio, em leitura e escrita.** Motivo: é a única permissão do token que está só em leitura.

**Pedido ao Paulo.** No DevCenter, na aplicação, deixe "Métricas do negócio" em **leitura e escrita** e autorize a aplicação de novo. A reautorização é necessária porque o escopo novo só entra num token novo. Depois eu testo de novo `/products/MLB22834019/items`, e também `buy_box_winner` e `/items/{id}` de outro vendedor.

**Os outros bloqueios não são de permissão funcional**, pelo texto da própria resposta:

- `/items?ids=`: o recurso foi descontinuado. O substituto `/items/bulk` já funciona.
- `/sites/MLB/search`: "forbidden", sem a policy.
- `/items/{id}` de outro vendedor: "access_denied".
- `/user-products` de outro vendedor: "caller is not allowed".
- benchmarks: "Invalid caller.id".

Para esses, ativar permissão provavelmente não resolve (suposição). Teste definitivo: refazer todos depois da mudança no DevCenter.
