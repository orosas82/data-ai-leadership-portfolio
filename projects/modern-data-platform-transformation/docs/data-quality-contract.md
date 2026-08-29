# Data-quality contract

This contract turns “trusted data” into observable, owned standards.

| Dimension | Standard | Example control | Response when breached |
| --- | --- | --- | --- |
| Freshness | Daily revenue data available by 08:00 CT | Latest load timestamp | Alert owner; show dashboard warning |
| Completeness | Required order attributes populated | Null-rate test | Quarantine invalid records; open source issue |
| Uniqueness | One record per business order ID | Unique-key test | Stop publication if duplication affects KPIs |
| Validity | Revenue is non-negative; dates are ordered | Accepted-range test | Reject invalid records and investigate |
| Reconciliation | Certified revenue agrees with Finance within agreed tolerance | Parallel-run comparison | Escalate to Finance and product owner |

Quality checks are not simply technical alerts. Each one has a business impact, an accountable responder, a triage time expectation, and a documented decision about whether consumption may continue.
