"""Rule-based resume parser built on spaCy's tokenizer and PhraseMatcher."""
import re

import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.blank("en")  # tokenizer only; no model download needed

DEGREES = ["B.Tech", "M.Tech", "B.E.", "M.E.", "B.Sc", "M.Sc", "B.Com", "M.Com",
           "B.Des", "M.Des", "MDes", "BCA", "MCA", "BBA", "MBA", "MA", "BA",
           "PGDM", "CA", "PhD", "Diploma"]
degree_matcher = PhraseMatcher(nlp.vocab, attr="ORTH")
degree_matcher.add("DEGREE", [nlp.make_doc(d) for d in DEGREES])

COMPANY_ALIASES = {"tata consultancy services": "TCS"}

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE_RE = re.compile(r"(?<![\w.])(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)")
YEARS_RE = re.compile(r"(\d{1,2})\+?\s*(?:years?|yrs?)\b", re.I)
SKILL_HEADER_RE = re.compile(
    r"^(?:(?:technical|core|tech|key|tools\s*&)\s+)?"
    r"(?:skills?(?:\s+set)?|competencies|expertise|specialties|tools|tech)\s*:\s*(.+)$", re.I)
PERIOD_RE = re.compile(r"\(([^()]*(?:(?:19|20)\d{2}|present)[^()]*)\)", re.I)


def _lines(text):
    # The CSV stores line breaks as the two characters backslash + n.
    return [l.strip() for l in text.replace("\\n", "\n").split("\n") if l.strip()]


def _name(lines):
    if not lines:
        return ""
    first = re.split(r"\s*\|\s*|\s+[-–]\s+", lines[0])[0].strip()
    return first.title() if first.isupper() else first


def _skills(lines):
    for line in reversed(lines):
        m = SKILL_HEADER_RE.match(line)
        if m:
            body = re.sub(r"\s*\([^)]*\)", "", m.group(1))  # "Python (Pandas)" -> "Python"
            return [s.strip(" .") for s in re.split(r"[,;]", body) if s.strip(" .")]
    return []


def _education(lines):
    for line in lines:
        body = re.sub(r"^education\s*:\s*", "", line, flags=re.I)
        if any(start == 0 for _, start, _ in degree_matcher(nlp.make_doc(body))):
            body = re.sub(r"[()]", "", body).replace(";", ",")
            return re.sub(r"(?<![,\s])\s+((?:19|20)\d{2})$", r", \1", body)
    return ""


def _companies(lines):
    found = []
    for line in lines:
        # One line can hold several jobs, separated by "|" or "), ".
        for seg in re.split(r"\s*\|\s*|(?<=\)),\s*", line):
            m = PERIOD_RE.search(seg)
            if not m:
                continue
            head = seg[:m.start()].strip(" -•")
            if re.search(r"\bat\s", head):
                org = re.split(r"\bat\s", head)[-1]
                org = re.split(r"\s+as\s", org)[0]
            elif re.search(r"\s[-–]\s", head):
                org = re.split(r"\s[-–]\s", head)[-1]
            elif ":" in head:
                org = head.split(":")[-1]
            elif "," in head:
                org = head.split(",")[-1]
            else:
                continue
            org = org.strip(" ,:")
            org = COMPANY_ALIASES.get(org.lower(), org)
            if org and org not in found:
                found.append(org)
    return found


def parse_resume(text):
    lines = _lines(text)
    joined = "\n".join(lines)
    email = EMAIL_RE.search(joined)
    phone = PHONE_RE.search(joined)
    years = YEARS_RE.search(joined)
    return {
        "name": _name(lines),
        "email": email.group(0) if email else "",
        "phone": phone.group(0) if phone else "",
        "years_experience": int(years.group(1)) if years else None,
        "skills": _skills(lines),
        "education": _education(lines),
        "previous_companies": _companies(lines),
    }
