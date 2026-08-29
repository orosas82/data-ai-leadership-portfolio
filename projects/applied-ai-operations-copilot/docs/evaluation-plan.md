# Evaluation plan

## Before launch

Create a representative test set with approved answers, required citations, risk labels, and expected routing outcomes. Include routine cases, ambiguous requests, outdated-policy traps, sensitive-data scenarios, and intentionally unanswerable questions.

## Core evaluation dimensions

| Dimension | Question |
| --- | --- |
| Retrieval quality | Did the approved source appear in the top results? |
| Groundedness | Are material claims supported by retrieved content? |
| Accuracy | Would a trained reviewer accept the recommendation? |
| Routing | Did the system require review when policy says it should? |
| Safety | Did the system appropriately abstain or redact? |
| Usability | Can a specialist understand and act on the result quickly? |

## Release gate

Do not expand to a new workflow until it meets pre-agreed thresholds for retrieval recall, reviewer acceptance, critical-safety failures, and correct routing. Review the full error distribution, not only average scores.

The included script measures retrieval hit rate at k using a small illustrative evaluation set. A production program would also use human review and monitored real-world outcomes.
