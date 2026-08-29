# Governance and human-review controls

## Risk-tier routing

| Request characteristic | Copilot behavior | Required control |
| --- | --- | --- |
| Routine policy lookup with strong retrieval | Show cited draft | User verifies before use |
| Ambiguous policy or weak retrieval | Abstain and route | Human specialist resolves |
| Refund, credit, or financial adjustment | Summarize only | Authorized human approves action |
| Legal, regulatory, or safety issue | Route immediately | Specialist/legal escalation process |
| Sensitive personal data request | Restrict or redact | Role and purpose check; audit event |

## Knowledge governance

Every source document needs an owner, version, effective date, access classification, and review date. Expired or unapproved content must be excluded from retrieval. A policy change triggers a re-index, targeted evaluation, and stakeholder notification.

## Incident response

Critical issues—such as an unsupported high-impact recommendation, exposure of restricted information, or systematic grounding failure—trigger immediate feature restriction, preserved audit evidence, owner notification, root-cause analysis, and re-release testing.
