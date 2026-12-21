import re

def parse_resume(text):
    def grab(pattern, flags=re.I):
        m = re.search(pattern, text, flags)
        return m.group(1).strip() if m else ""
    name = grab(r"^Name:\s*(.+)$", re.M)
    email = grab(r"\b([A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,})\b")
    phone = grab(r"^Phone:\s*([+\d][\d -]{7,})$", re.M)
    exp = grab(r"^Experience:\s*(\d+(?:\.\d+)?)\s*years?", re.M)
    skills = grab(r"^Skills:\s*(.+)$", re.M)
    education = grab(r"^Education:\s*(.+)$", re.M)
    company = grab(r"^Previous Company:\s*(.+)$", re.M)
    return {"name":name, "email":email, "phone":phone,
            "years_experience":float(exp) if exp else None,
            "skills": [s.strip() for s in skills.split(",") if s.strip()],
            "education":education, "previous_companies":company}
