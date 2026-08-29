# Architecture and operating model

## Data flow

```text
Commerce + fulfillment events
             |
             v
      Raw orders (immutable)
             |
             v
 Staging: typed, standardized, validated
             |
             v
 Fact orders: one governed row per order
             |
             +--> Executive KPI model --> dashboard / monthly business review
             +--> Quality exceptions --> analytics engineering triage
```

## Modelling decisions

- **Order grain is non-negotiable.** One order ID maps to one record in the fact table, preventing revenue and delivery metrics from being double counted.
- **Cancelled orders are excluded from commercial and delivery KPIs.** The rule is encoded once in the fact model.
- **Delivery timing is derived centrally.** No dashboard author calculates a separate interpretation of “on time.”
- **Quality failures are surfaced, not silently dropped.** Invalid dates, duplicate IDs, negative values, and implausible delivery intervals are operational exceptions.

## Governance cadence

| Activity | Owner | Frequency | Decision enabled |
| --- | --- | --- | --- |
| Pipeline health and exception review | Analytics Engineering | Daily | Fix trust issues before reporting |
| KPI review | Ecommerce + Finance | Weekly | Respond to demand or service shifts |
| Business review | Leadership team | Monthly | Reprioritize commercial and operational bets |
| Definition review | Data product council | Quarterly | Keep metric contracts aligned to strategy |

## Production evolution

At scale, raw data would land through managed ingestion; SQL models would run in an orchestrator with freshness and schema tests; access would be role-based; and KPI definitions would be published in a semantic layer. This example focuses on the core decisions that remain relevant regardless of tool choice.
