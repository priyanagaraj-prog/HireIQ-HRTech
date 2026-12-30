"""Transparent job-description matching. This is a recruiter aid, not a hiring decision."""
import re

def _norm(s): return re.sub(r'[^a-z0-9+#.]', '', str(s).casefold())
def score_resume(resume: dict, job: dict) -> dict:
    required = [x.strip() for x in str(job.get('required_skills','')).split('|') if x.strip()]
    candidate = {_norm(x) for x in resume.get('skills', [])}
    matched = [x for x in required if _norm(x) in candidate]
    missing = [x for x in required if _norm(x) not in candidate]
    skill_pct = len(matched)/len(required)*100 if required else 0.0
    exp = resume.get('years_experience')
    minimum = float(job.get('minimum_experience_years') or 0)
    exp_pct = 100.0 if exp is not None and (minimum == 0 or exp >= minimum) else (max(0.0, float(exp or 0)/minimum*100) if minimum else 0.0)
    edu_req = str(job.get('education_requirement','')).casefold()
    edu = str(resume.get('education') or '').casefold()
    edu_pct = 100.0 if not edu_req or any(k in edu for k in ['bachelor','b.tech','b.e.','b.sc','m.tech','m.sc','mca','bca']) and any(k in edu_req for k in ['bachelor','degree']) else (60.0 if edu and edu_req and ('computer' in edu or 'engineering' in edu) else 0.0)
    total = round(0.70*skill_pct + 0.20*exp_pct + 0.10*edu_pct, 2)
    return {"match_score": total, "score_breakdown": {"skills_70_percent": round(skill_pct,2), "experience_20_percent": round(exp_pct,2), "education_10_percent": round(edu_pct,2)}, "matched_skills": matched, "missing_skills": missing,
            "experience_requirement_met": bool(exp is not None and exp >= minimum), "note": "Decision-support only. A recruiter must review the evidence; do not auto-reject candidates."}
