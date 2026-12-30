# HireIQ HR Tech | Week 2 Working Prototype

A runnable Python prototype covering the seven-field resume parser, explainable JD-match scorer, FastAPI service and three-resume demo.

> **Data and evaluation caveat:** the included records and the ten reference ratings are synthetic learning data, not official HireIQ applicant data or recruiter judgments. The supplied source URLs were inaccessible in the earlier project work. This prototype demonstrates a working workflow; it does not establish client acceptance or production readiness. Mentor confirmation of official test data, field rules, supported formats, scoring rubric and deployment/privacy requirements remains necessary.

## Features
- Extracts name, email, phone, years of experience, skills, education and previous companies from resume text.
- Explainable 0-100 JD score: skills 70%, experience 20%, education proxy 10%; returns matched and missing skills. Weights are configurable in `src/scorer.py`.
- FastAPI endpoints: `/health`, `/job-descriptions`, `/parse-resume`, `/match-resume`, `/parse-file`.
- Three reproducible sample resumes and command-line demo.
- Evaluation script reports per-field precision/recall/F1 on the held-out 20 synthetic resumes and Spearman/Pearson correlation on ten synthetic pairs.

## Setup (Python 3.11 recommended)
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# If PowerShell blocks activation, use: .venv\Scripts\python.exe -m pip install -r requirements.txt
python -m pip install -r requirements.txt
```

## Run
```bash
python evaluate.py
python demo.py
uvicorn app:app --reload
```
Open `http://127.0.0.1:8000/docs` for interactive API documentation.

## API examples
`POST /parse-resume` JSON: `{"resume_text":"...resume text..."}`
`POST /match-resume` JSON: `{"resume_text":"...resume text...","jd_id":"JD001"}`
`POST /parse-file` multipart upload: `.txt`, `.docx`, or text-based `.pdf` (2 MB prototype limit). Scanned PDFs/OCR are not supported.

## Evaluation protocol
The parser uses HIR001-HIR010 as development examples and HIR011-HIR030 as the held-out synthetic test set. Structured CSV columns and JSON ground truth are used only by evaluation, not supplied to the parser. Field metrics are exact normalized record-level matches. JD scoring is compared with ten illustrative scores using Spearman and Pearson correlation. Read `outputs/evaluation_summary.json` after running `evaluate.py`.

## Limitations and human oversight
This is a transparent baseline, not a trained production NLP model. Skills use a maintained phrase vocabulary; ambiguous layouts, overlapping employment dates, OCR, uncommon skill synonyms and multi-column resumes need additional handling. Education scoring is a simple lexical proxy and should be reviewed. Never use the score as an automatic reject/accept decision; recruiters must review source evidence. Do not commit real candidate personal data.

## Project structure
- `app.py`: FastAPI service
- `src/parser.py`, `src/scorer.py`: core logic
- `evaluate.py`: reproducible evaluation
- `demo.py`, `demo_samples/`: three-resume demo
- `data/`: synthetic source pack and provenance
- `outputs/`: generated metrics and predictions
- `docs/`: approach, risk register, API guide
