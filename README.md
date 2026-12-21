# HireIQ HR Tech Week 1 Revision Pack

## Contents
- `docs/HireIQ_Week1_Detailed_Plan_and_Metrics.pdf`: one-page execution plan and metric/acceptance table.
- `data/hr_tech_resumes.csv`: 30 fictional resume records with `resume_text` input and structured reference labels.
- `data/hr_tech_jd_samples.csv`: 5 fictional job descriptions.
- `data/hr_tech_evaluation.json`: train/test ID split and 10 illustrative resume/JD score pairs.
- `code/resume_parser.py`: baseline rule-based parser.
- `code/HireIQ_Synthetic_Baseline.ipynb`: reproducible parser metric and JD-score demonstration.

## Run
From this folder:
```bash
python -m pip install pandas scikit-learn scipy jupyter
jupyter notebook code/HireIQ_Synthetic_Baseline.ipynb
```
Run all cells. The notebook uses `data/` relative to the project root.

## Data provenance and limitations
All records are fictional and generated for development practice. They are not supplied by HireIQ HR Tech or Cynaris Solutions. Email addresses use `example.com`. The records are clean labelled text templates and do not represent real applicant data or varied PDF/DOCX/scanned layouts. The illustrative human scores are synthetic, not recruiter judgments. Never describe these results as client acceptance results.

## Open client questions
1. Please provide working authenticated links or direct access to the three official data files.
2. Are synthetic records approved for interim development only?
3. What are the official 20 parser test resumes and field-level gold labels?
4. Can the client provide the 10 resume/JD pairs and recruiter scores, and confirm the required correlation metric/threshold?
5. Which file formats, experience-calculation rules, skill taxonomy, education rules and scoring weights should be used?
6. Is a local demo API sufficient, or is deployment required?
