# Applied AI Operations Copilot

[← Portfolio home](../../README.md)

## Executive summary

This case study designs an AI copilot for customer and operations teams that need faster access to current policies, process guidance, and case context. The product does not replace accountable people: it retrieves approved knowledge, prepares a cited draft, and routes sensitive or high-impact actions to human review.

The leadership question is not “where can we add a chatbot?” It is: **which workflow can safely become faster, more consistent, and measurably better with AI assistance?**

## Target workflow

An operations specialist receives a customer request such as a delivery exception, refund question, or policy clarification. The copilot:

1. Identifies the request category and risk level.
2. Retrieves approved, versioned policy content and relevant case context.
3. Produces a concise, cited answer or recommended next step.
4. Requires human review when the request involves money movement, legal/regulatory language, sensitive data, or low retrieval confidence.
5. Records feedback so the product can be evaluated and improved.

## Why this use case

| Selection criterion | Why it matters |
| --- | --- |
| High-frequency work | Creates enough volume for measurable time savings |
| Repeatable guidance | Knowledge can be curated, versioned, and retrieved |
| Bounded authority | The assistant recommends; authorized people decide or act |
| Clear quality signal | Answers can be reviewed for grounding, accuracy, and usefulness |
| Operational value | Faster handling and fewer inconsistent responses improve customer experience |

## What is included

| Area | Deliverable |
| --- | --- |
| Product and value case | [Use case and success measures](docs/use-case-and-value.md) |
| Architecture | [Grounded copilot design](docs/architecture.md) |
| Governance | [Risk and human-review controls](docs/governance-and-controls.md) |
| Evaluation | [Evaluation plan](docs/evaluation-plan.md) and sample cases |
| Prototype controls | [Routing policy](python/triage_policy.py) |
| Evaluation utility | [Retrieval evaluation script](python/evaluate_retrieval.py) |

## Product boundaries

- The copilot does **not** autonomously issue refunds, alter orders, approve exceptions, or send external communications.
- It must cite approved source material for any policy recommendation.
- It must decline or route requests outside the approved knowledge base.
- It may use customer data only through role-based, purpose-limited access.
- Policy owners—not the model—remain accountable for what guidance is current.

## Leadership evidence

This project demonstrates how to move from an AI idea to a controlled product: define the workflow boundary, establish an evaluation baseline, set risk controls before launch, instrument adoption, and expand only after demonstrated value and safety.
