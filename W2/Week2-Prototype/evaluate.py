from pathlib import Path
import json, pandas as pd
from src.parser import parse_resume, FIELDS
from src.scorer import score_resume
from scipy.stats import spearmanr, pearsonr
ROOT=Path(__file__).parent; data=ROOT/'data'; out=ROOT/'outputs'; out.mkdir(exist_ok=True)
resumes=pd.read_csv(data/'hr_tech_resumes.csv').fillna(''); jobs=pd.read_csv(data/'hr_tech_jd_samples.csv').fillna('')
eval_data=json.loads((data/'hr_tech_evaluation.json').read_text(encoding='utf-8'))
protocol=eval_data['evaluation_protocol']['resume_parser']; test_ids=set(protocol['test_resume_ids']); truth={x['resume_id']:x for x in eval_data['resume_ground_truth']}
preds={r.resume_id:parse_resume(r.resume_text) for r in resumes.itertuples()}
rows=[]
for field in FIELDS:
 tp=fp=fn=0
 for rid in sorted(test_ids):
  p=preds[rid].get(field); g=truth[rid].get(field)
  norm=lambda x: json.dumps(sorted(str(v).strip().casefold().rstrip(' .;,') for v in x),sort_keys=True) if isinstance(x,list) else (json.dumps(x,sort_keys=True).casefold() if isinstance(x,dict) else ('' if x is None else str(x).strip().casefold().rstrip(' .;,')))
  # field-level exact match with normalized scalar/list comparison; count each resume as one instance.
  if norm(p)==norm(g): tp+=1
  elif norm(p) and norm(p) not in ('[]','null'): fp+=1; fn+=1
  else: fn+=1
 precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0; f1=2*precision*recall/(precision+recall) if precision+recall else 0
 rows.append({'field':field,'precision':precision,'recall':recall,'f1':f1,'test_resumes':len(test_ids)})
pd.DataFrame(rows).to_csv(out/'parser_field_metrics.csv',index=False)
with (out/'parser_test_predictions.json').open('w',encoding='utf-8') as f: json.dump({k:preds[k] for k in sorted(test_ids)},f,indent=2)
jobmap={j['jd_id']:j for j in jobs.to_dict(orient='records')}; score_rows=[]
for pair in eval_data['human_scored_jd_pairs']:
 rid=pair['resume_id']; jd=jobmap[pair['jd_id']]; s=score_resume(preds[rid],jd)
 score_rows.append({'resume_id':rid,'jd_id':pair['jd_id'],'job_title':jd['job_title'],'system_score':s['match_score'],'human_score':pair['human_score'],'matched_skills':'|'.join(s['matched_skills']),'missing_skills':'|'.join(s['missing_skills'])})
df=pd.DataFrame(score_rows); df.to_csv(out/'jd_pair_scores.csv',index=False)
sp=float(spearmanr(df.system_score,df.human_score).statistic); pe=float(pearsonr(df.system_score,df.human_score).statistic)
summary={'data_notice':eval_data['synthetic_data_notice'],'parser_test_count':len(test_ids),'parser_all_fields_f1_above_0_85':bool(all(x['f1']>0.85 for x in rows)),'jd_pair_count':len(df),'spearman_rho':sp,'pearson_r':pe,'correlation_is_illustrative_only':True}
(out/'evaluation_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(pd.DataFrame(rows).to_string(index=False)); print('\nJD correlations:',summary)
