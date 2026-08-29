# Target platform architecture

## Reference flow

```text
Operational systems / SaaS / files
                |
                v
        Managed ingestion layer
                |
                v
  Raw zone: immutable, access-controlled history
                |
                v
 Standardized layer: typed, tested, documented records
                |
                v
 Curated data products: domain facts, dimensions, KPI marts
                |
        +-------+--------+
        |                |
        v                v
 Semantic / metrics   AI and operational
 layer                applications
        |
        v
 Dashboards, analysis, and business reviews
```

## Layers and accountabilities

| Layer | Purpose | Accountable owner |
| --- | --- | --- |
| Raw | Preserve source fidelity and historical replay | Data Engineering |
| Standardized | Clean, type, and validate source entities | Analytics Engineering |
| Curated | Publish reusable domain data products | Domain data-product owner |
| Semantic | Define consistent business metrics | Analytics + Finance partner |
| Consumption | Enable governed decisions and workflows | Business function owner |

## Non-functional requirements

- Role-based access and classification for sensitive fields.
- Source-to-dashboard lineage for certified KPIs.
- Automated freshness, schema, uniqueness, and referential-integrity tests.
- Monitored costs, workloads, and service-level expectations.
- Version-controlled transformation logic and documented release practices.

## Why this architecture works

It separates storage, transformation, meaning, and consumption. That prevents BI reports from becoming the place where business logic hides, while still allowing business teams to receive usable value early in the migration.
