# Proposed Architecture and Workflow

```text
Resume (PDF/DOCX)
      |
      v
File validation (type, size, readability)
      |
      v
Text extraction + normalization
      |
      v
Seven-field parser (rules + spaCy patterns)
      |
      +----> Structured JSON + evidence / uncertainty
      |
      v
JD scorer (job-related skills, experience, stated qualifications)
      |
      v
Score + matched / missing criteria + explanation
      |
      v
FastAPI response / Swagger UI
      |
      v
Recruiter review (human decision only)
```

## Components
- `ingestion`: validates file extension, size and readability.
- `extraction`: extracts text from supported PDF/DOCX formats.
- `parser`: maps text to the seven mentor-approved fields and preserves evidence where feasible.
- `scorer`: compares resume evidence with explicit job-related criteria using configurable weights.
- `api`: exposes health, parse and agreed match routes with Pydantic schemas.
- `evaluation`: calculates field-level parser metrics and scorer correlation on held-out labelled data.
- `demo`: runs three synthetic or approved de-identified sample resumes.

## Privacy and safety controls
Do not log raw resume text; minimize retention; delete temporary files; use only synthetic or approved data; do not use protected or irrelevant personal attributes; do not automate accept/reject decisions.
