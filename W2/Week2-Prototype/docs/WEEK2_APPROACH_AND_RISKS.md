# Week 2 approach, tools and risks

## Deliverable 1: seven-field resume parser
**Method:** Extract text, normalize whitespace, apply deterministic regex for contact details and experience, and section-aware phrase extraction for skills, education and previous companies. Return null for absent fields rather than inventing values. Evaluate each field separately on the 20 held-out synthetic records.
**Tools:** Python 3.11, spaCy (optional extension point), regular expressions, pandas, Pydantic; PDF/DOCX text extraction through pypdf/python-docx.
**Output/check:** JSON for seven fields; per-field precision, recall and F1 table. Target is F1 > 0.85 per field on the agreed official test set. Current prototype metrics are only synthetic workflow evidence.

## Deliverable 2: JD-match scorer
**Method:** Explainable weighted score: required skill coverage 70%, experience fit 20%, education proxy 10%. Return matched/missing requirements and component scores.
**Tools:** Python, pandas, scikit-learn/scipy for evaluation, configurable rule-based matching.
**Output/check:** 0-100 score for each of ten pairs; compare against human ratings using Spearman (primary) and Pearson (secondary). The real rating rubric and correlation threshold require mentor approval.

## Deliverable 3: FastAPI endpoint
**Method:** Expose health, JD listing, text parsing, resume/JD matching and file upload routes with request validation, size/type checks and readable errors.
**Tools:** FastAPI, Uvicorn, Pydantic, pytest.
**Output/check:** Interactive Swagger docs at `/docs`; endpoint smoke tests and valid/invalid request checks.

## Deliverable 4: three-resume demo
**Method:** Run three synthetic sample resumes against JD001 and show parsed fields, component scores, matched skills and missing skills.
**Tools:** Python CLI, pandas, FastAPI Swagger UI.
**Output/check:** Reproducible output from `python demo.py`; manually review extraction and score explanations.

## Risks and mitigations
| Risk / open question | Mitigation / owner |
|---|---|
| Official data pack unavailable; current data is synthetic | Mentor/client to share authenticated files; keep provenance label and avoid acceptance claims. |
| Ground-truth labels / F1 normalization unclear | Agree field definitions, null handling and normalization with mentor/recruiter before final test. |
| Resume layout variation and scanned PDFs | Confirm PDF/DOCX/OCR scope; add OCR only if approved; test representative formats. |
| Skill synonyms and false matches | Maintain an approved skill taxonomy; return evidence and allow recruiter review. |
| Experience calculation ambiguity | Agree treatment of internships, overlaps and gaps with recruiter. |
| JD scores may disagree with recruiters | Obtain ten genuine ratings and shared rubric; validate weights and correlation threshold. |
| Education proxy may encode poor assumptions | Keep low weight, disclose logic, ask mentor to approve or replace with explicit requirement checks. |
| Candidate privacy / data leakage | Use synthetic/de-identified data, avoid logging resume bodies, restrict access and confirm retention policy. |
| API file upload failures / abuse | Validate type/size, handle errors, avoid persistent uploads; add auth before deployment. |
| Small team / seed-stage hosting budget | Prefer local open-source stack; estimate costs before hosting or using paid models. |

## Approval gate
Mentor confirmation is pending. Confirm official data, seven field definitions, accepted formats, experience rules, skill taxonomy, human-score rubric/threshold, scoring weights, API/deployment scope and privacy requirements before representing this as client-approved.
