from pathlib import Path
import pandas as pd
from src.parser import parse_resume
from src.scorer import score_resume
ROOT=Path(__file__).parent
resumes=pd.read_csv(ROOT/'data/hr_tech_resumes.csv').fillna('')
jobs=pd.read_csv(ROOT/'data/hr_tech_jd_samples.csv').fillna('')
job=jobs[jobs.jd_id=='JD001'].iloc[0].to_dict()
for rid in ['HIR011','HIR012','HIR026']:
 row=resumes[resumes.resume_id==rid].iloc[0]
 parsed=parse_resume(row.resume_text)
 result=score_resume(parsed,job)
 print('\n'+'='*72+'\n',rid,parsed['name'],'|',job['job_title'])
 print('Extracted:',parsed)
 print('Match:',result['match_score'],'/100 | matched:',result['matched_skills'],'| missing:',result['missing_skills'])
