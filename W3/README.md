# HireIQ Resume Parser (Week 3)

Extracts 7 fields from resume text: name, email, phone, years of experience,
skills, education and previous companies. Uses spaCy (tokenizer and PhraseMatcher)
with regex and section-based rules.

## Run
```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m hireiq.evaluate       # metric table
python -m hireiq.experiments    # experiment log
pytest -q
uvicorn api:app --reload        # http://127.0.0.1:8000/docs
```
Notebook: `HireIQ_Week3_Parser.ipynb`

## Results (F1 per field)
| Field | R001-R010 (dev) | R011-R020 (test) | All 20 | New layouts (6) |
|---|---|---|---|---|
| name | 1.000 | 1.000 | 1.000 | 0.833 |
| email | 1.000 | 1.000 | 1.000 | 1.000 |
| phone | 1.000 | 1.000 | 1.000 | 0.800 |
| years_experience | 1.000 | 1.000 | 1.000 | 0.909 |
| skills | 1.000 | 1.000 | 1.000 | 0.909 |
| education | 1.000 | 1.000 | 1.000 | 0.889 |
| previous_companies | 1.000 | 1.000 | 1.000 | 0.833 |

Acceptance (F1 > 0.85 per field on the 20 resumes): **met**. years_experience MAE: 0.0.

## Approaches compared (evaluated on R011-R020)
| Approach | name F1 | skills F1 | companies F1 |
|---|---|---|---|
| E1 pretrained `en_core_web_sm` | 0.500 | n/a | 0.063 |
| E2 spaCy NER trained on R001-R010 | 0.588 | 0.876 | 0.737 |
| E3 matcher + rules (chosen) | 1.000 | 1.000 | 1.000 |

## How fields are scored
- name, email, phone, years: case-insensitive exact match.
- skills, companies: set overlap, micro-averaged.
- education: word-level overlap, punctuation ignored.

## Data preparation
- Literal `\n` in `raw_text` is converted to line breaks.
- Bracketed detail is dropped from skills: `Python (Pandas)` becomes `Python`.
- `Tata Consultancy Services` is mapped to `TCS`, matching the labels.

## Limits
- **The test split is not blind.** All 20 resumes were seen while the rules were
  written, so 1.000 overstates performance on real resumes.
- The new-layout set is small (6) and self-written. The parser was not changed after it.
- Known failures there: a `RESUME` title read as the name, spaced or `0`-prefixed
  phone numbers, years written as words, "Bachelor of ..." degrees, bulleted skill
  lists, and job lines without brackets.
- Only plain text is accepted (no PDF or DOCX reading).

## Next steps
Label 200+ varied resumes, keep a blind test set, and train the NER model on them,
using rules for email and phone. JD-match scorer is a later milestone.
