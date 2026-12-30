from src.parser import parse_resume
from src.scorer import score_resume

def test_parser_extracts_seven_fields():
 text="""Neel Patel
Email: neel.patel@example.com
Phone: +91-00000-00011
Professional Summary: Candidate with 4.5 years of professional experience.
Skills: Python, FastAPI, Flask, PostgreSQL, Docker, Git.
Education: B.Tech Information Systems, Eastgate University, 2020.
Previous Companies: APIWorks, FinLoop."""
 p=parse_resume(text)
 assert p['name']=='Neel Patel' and p['email']=='neel.patel@example.com'
 assert p['years_experience']==4.5 and 'FastAPI' in p['skills']
 assert p['previous_companies']==['APIWorks','FinLoop']

def test_score_is_bounded_and_explainable():
 p={'skills':['Python','FastAPI'],'years_experience':3,'education':'B.Tech Computer Science'}
 j={'required_skills':'Python|FastAPI|spaCy','minimum_experience_years':2,'education_requirement':"Bachelor's degree in Computer Science"}
 s=score_resume(p,j)
 assert 0 <= s['match_score'] <= 100
 assert s['matched_skills']==['Python','FastAPI'] and s['missing_skills']==['spaCy']
