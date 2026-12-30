# Acceptance Criteria and Evidence Matrix

| Deliverable | Proposed acceptance check | Evidence to submit | Status at Week 2 |
|---|---|---|---|
| Seven-field parser | 20 held-out labelled resumes; precision, recall and F1 per field; F1 > 0.85 for each field | Field dictionary, ground truth, predictions, metric table, error review | Planned; data/field definitions to confirm |
| JD match scorer | 10 resume–JD pairs; score and explanation; compare with human reference scores using Spearman correlation; threshold to confirm | Rubric, pair outputs, correlation summary, disagreement notes | Planned; rubric and ratings to confirm |
| FastAPI endpoint | Health and agreed parse/match routes; valid and invalid input tests; predictable errors | Source, test results, API examples, run instructions | Planned |
| Three-resume demo | Three synthetic/approved examples run reproducibly; outputs reviewed; no real personal data exposed | Sample inputs, outputs/screenshots, demo README | Planned; sample approval to confirm |

**Important:** Week 2 defines the plan. It is not evidence that these implementation targets have already been achieved. The exact seven fields, file formats, human scoring rubric, correlation threshold, and hosting/UI requirements require mentor confirmation.
