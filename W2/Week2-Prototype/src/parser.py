"""Explainable resume information extraction for the HireIQ prototype."""
import re
from typing import Any

FIELDS = ["name", "email", "phone", "years_experience", "skills", "education", "previous_companies"]

# Explicit vocabulary used for phrase extraction. Add approved aliases after mentor review.
SKILL_TERMS = sorted(set("""Python SQL Java JavaScript TypeScript Angular HTML CSS REST APIs FastAPI Flask Django PostgreSQL SQLite Redis Docker Kubernetes AWS Azure GCP Git GitHub CI/CD Linux NumPy Pandas Matplotlib Excel Power BI Tableau Statistics Machine Learning Deep Learning PyTorch TensorFlow Keras Scikit-learn XGBoost SHAP Feature Engineering MLflow NLP spaCy NER Information Extraction Regex Transformers HuggingFace RAG LLMs LangChain Vector Databases TF-IDF Cosine Similarity Text Cleaning OpenCV Computer Vision Spark Kafka Airflow Snowflake ETL Data Engineering Jupyter""".split("|")), key=len, reverse=True)
# Keep multi-word entries and common punctuation as phrases.
SKILL_TERMS = [x.strip() for x in "Python|SQL|Java|JavaScript|TypeScript|Angular|HTML|CSS|REST APIs|FastAPI|Flask|Django|PostgreSQL|SQLite|Redis|Docker|Kubernetes|AWS|Azure|GCP|Git|GitHub|CI/CD|Linux|NumPy|Pandas|Matplotlib|Excel|Power BI|Tableau|Statistics|Machine Learning|Deep Learning|PyTorch|TensorFlow|Keras|Scikit-learn|XGBoost|SHAP|Feature Engineering|MLflow|NLP|spaCy|NER|Information Extraction|Regex|Transformers|HuggingFace|RAG|LLMs|LangChain|Vector Databases|TF-IDF|Cosine Similarity|Text Cleaning|OpenCV|Computer Vision|Spark|Kafka|Airflow|Snowflake|ETL|Data Engineering|Jupyter|MLOps|C++|Data Augmentation|Spring Boot|Microservices|Pydantic".split('|')]

def _line(text: str, label: str):
    m = re.search(rf"(?im)^\s*{re.escape(label)}\s*:\s*(.*?)\s*$", text)
    return m.group(1).strip() if m else None

def parse_resume(text: str) -> dict[str, Any]:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Resume text must be a non-empty string")
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    name = _line(text, "Name") or (lines[0] if lines and not re.search(r'@|phone', lines[0], re.I) else None)
    email_match = re.search(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", text, re.I)
    phone_match = re.search(r"(?im)^\s*Phone\s*:\s*([+\d][\d\s().-]{7,})\s*$", text)
    exp_match = re.search(r"(?i)(\d+(?:\.\d+)?)\s*\+?\s*years?\s+(?:of\s+)?(?:professional\s+)?experience", text)
    if not exp_match:
        exp_match = re.search(r"(?im)^\s*Experience\s*:\s*(\d+(?:\.\d+)?)", text)
    skill_line = _line(text, "Skills")
    found = []
    haystack = (skill_line or text).casefold()
    for term in SKILL_TERMS:
        if re.search(rf"(?<![\w]){re.escape(term.casefold())}(?![\w])", haystack):
            found.append(term)
        # Education: support both labelled and common degree formats.
    edu = _line(text, "Education")

    if not edu:
        for line in lines:
            if re.search(
                r"(?i)\b(B\.?Tech|M\.?Tech|B\.?E\.?|M\.?E\.?|"
                r"B\.?Sc|M\.?Sc|BCA|MCA|MBA|Ph\.?D|Bachelor|Master|Diploma)\b",
                line
            ):
                edu = line
                break

    edu = edu.rstrip(" .;,") if edu else None

    # Previous companies: support labelled fields and phrases like
    # "Worked at TechNova and DataWorks".
    companies_line = (
        _line(text, "Previous Companies")
        or _line(text, "Previous Company")
    )

    if not companies_line:
        worked_match = re.search(
            r"(?im)^\s*(?:worked|employed)\s+(?:at|with)\s+(.+?)\s*$",
            text
        )
        if worked_match:
            companies_line = worked_match.group(1)

    companies = []
    if companies_line and not re.search(
        r"(?i)no previous|none|not listed",
        companies_line
    ):
        companies = [
            x.strip().rstrip(" .;")
            for x in re.split(r"\s*(?:,|;|\||\band\b|&)\s*", companies_line)
            if x.strip()
        ]
    return {"name": name, "email": email_match.group(0) if email_match else None,
            "phone": phone_match.group(1).strip() if phone_match else None,
            "years_experience": float(exp_match.group(1)) if exp_match else None,
            "skills": found, "education": edu, "previous_companies": companies}
