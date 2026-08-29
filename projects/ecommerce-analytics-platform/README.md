# Ecommerce Analytics Platform

[← Portfolio home](../../README.md)

## Executive summary

This flagship case study shows how an ecommerce organization can turn fragmented order data into a governed performance product for commercial and operations leaders. It is intentionally built with synthetic/public-data patterns so the approach is portable and non-proprietary.

The platform answers a small set of recurring executive questions:

- Are revenue and order demand growing?
- Is growth coming from order volume or basket value?
- Are customers receiving orders on time?
- Can leaders trust these measures enough to act on them?

## What is included

| Area | Deliverable |
| --- | --- |
| Business framing | This case study and KPI definitions |
| Data model | Order-grain fact model in [docs/architecture.md](docs/architecture.md) |
| Transformations | BigQuery-compatible SQL in [sql/](sql/) |
| Quality controls | Reusable Python checks in [python/quality_checks.py](python/quality_checks.py) |
| Demonstration data | [data/synthetic_orders.csv](data/synthetic_orders.csv) |
| Executive experience | [dashboard mockup](visuals/executive-commerce-dashboard.png) |

![Executive ecommerce performance dashboard](visuals/executive-commerce-dashboard.png)

The dashboard visual uses publicly available Olist marketplace data; the included CSV is a compact synthetic feed for safely running the example transformations and controls.

## Product design

**Primary users:** VP/Head of Ecommerce, commercial leaders, customer operations, finance partners, and analytics teams.

**Cadence:** daily operational monitoring and monthly business reviews.

**Source-of-truth grain:** one row per order. Metrics are aggregated only after paid, delivered, and promised dates are standardized.

**Ownership model:** Analytics Engineering owns transformation reliability; Ecommerce Operations owns delivery-status definitions; Finance validates revenue treatment; the business product owner sets decision priorities and adoption expectations.

## KPI contract

| KPI | Definition | Leadership use |
| --- | --- | --- |
| Gross revenue | Sum of paid order value, excluding cancelled orders | Commercial performance |
| Delivered orders | Count of distinct delivered order IDs | Demand and fulfillment scale |
| Average order value | Gross revenue / delivered orders | Basket quality and merchandising |
| Average delivery days | Average delivered date minus order date | Customer experience and operations |
| On-time delivery rate | Delivered orders on/before promised date / delivered orders | Service-level accountability |

## Architecture and operating model

See [docs/architecture.md](docs/architecture.md) for the layered model, quality gates, and governance responsibilities.

## How to run the example

The SQL files are written for BigQuery-style syntax. Load `data/synthetic_orders.csv` into a raw table, then run the numbered models in order. The Python quality check uses the standard library:

```text
python python/quality_checks.py data/synthetic_orders.csv
```

The sample is deliberately small. In production, the same design would be orchestrated, tested in CI, and exposed through a governed semantic layer or BI tool.

## Evidence of leadership judgment

The important choice here is not the dashboard. It is the KPI contract: agreed definitions, visible data-quality exceptions, clear ownership, and a delivery cadence tied to business decisions. That combination makes analytics a dependable operating product rather than a reporting exercise.
