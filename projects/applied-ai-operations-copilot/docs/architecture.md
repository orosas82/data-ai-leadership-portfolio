# Grounded copilot architecture

```text
Approved policy content + versioned process knowledge
                         |
                         v
      Ingestion, classification, access tagging, and indexing
                         |
                         v
User request + permitted case context --> retrieval --> relevance / confidence checks
                                                     |
                                                     v
                                  LLM produces cited draft or safe abstention
                                                     |
                                                     v
                            triage policy --> human review / draft display
                                                     |
                                                     v
                   feedback, evaluation traces, audit records, and monitoring
```

## Design choices

- **Retrieval before generation:** answers are anchored in approved, versioned source content.
- **Citations are required:** users can inspect the policy basis rather than relying on model authority.
- **Authorization is upstream:** retrieved content is filtered by the user’s access rights before it reaches the model.
- **Risk-based routing is deterministic:** high-risk categories and low-confidence results are handled by policy, not by model self-assessment alone.
- **Observability is first-class:** prompts, retrieved source versions, routing outcomes, and feedback support evaluation and incident investigation.

## Production integration

The copilot can surface inside a CRM or case-management system, but action tools should remain read-only until a separate control design and approval process supports limited automation. The architecture is vendor-neutral: model, vector store, and orchestration choices follow enterprise security and operating constraints.
