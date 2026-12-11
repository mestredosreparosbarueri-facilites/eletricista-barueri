# Modelo de dados compartilhado

## Entidades mínimas

### Product
- product_id: identificador interno estável.
- title: nome interno.
- brand, manufacturer_model, category.
- technical_specs: atributos técnicos confirmados.
- source_documents: documentos e referências.
- active_status.

### Variant / SKU
- sku_id, product_id, seller_sku.
- variation_name (ex.: 20A, branco, 220V).
- barcode/GTIN quando aplicável.
- unit_cost.
- cost_status: CONFIRMED | PROVISIONAL.
- cost_source, cost_verified_at.
- stock_on_hand, stock_reserved, replenishment_lead_time.

### Listing
- listing_id, channel, listing_type (CATALOG | OWN_LISTING | BUNDLE).
- platform_item_id.
- product_id / sku_id / bundle_id.
- title, attributes, description, image_assets.
- listing_status.

### Channel economics
- channel, category, price_band.
- commission_rate, fixed_fee, tax_rate.
- packaging_cost, label_cost.
- seller_freight_cost, other_variable_costs.
- effective_from, effective_to, source, verified_at.

### Sales fact
- date, channel, listing_id, sku_id.
- units, gross_revenue, discounts.
- refunds, cancellations, returns.
- ad_spend_attributed.
- platform_charges, freight_seller_paid.

### Bundle
- bundle_id, bundle_sku, components[{sku_id, quantity}].
- compatibility_validation.
- packaging_cost, assembly_cost.
- bundle_price, channel.
- status: IDEA | VALIDATING | APPROVED | ACTIVE | PAUSED.

### Opportunity
- opportunity_id, type, affected_skus, channel.
- evidence, assumptions, data_gaps.
- estimated_impact, confidence, effort, risk.
- IOC_score, recommended_action, approval_status.

## Regras de integridade
- Margem é calculada no nível SKU + variação + canal.
- Custo deve ter status, fonte e data.
- Kit tem composição explícita e custo calculado por componente.
- Dados históricos não podem ser sobrescritos; registrar snapshots.
- Tarifas precisam de vigência e fonte.
- Toda estimativa deve armazenar premissas e nível de confiança.
- Não misturar faturamento bruto, contribuição e lucro após publicidade.
