# Text for "Your Work / Summary"
Built a resume parser with spaCy (tokenizer and PhraseMatcher) plus section rules that extracts all 7 fields.
On the 20 provided resumes, F1 is 1.00 for every field (target > 0.85). Compared with pretrained spaCy NER
and a small custom NER model, the rules did best on R011-R020. All 20 resumes were seen during rule writing,
so this is not a blind result: on 6 new-layout resumes F1 ranged from 0.80 to 1.00, with name, phone and
previous companies below 0.85. Includes notebook, metric tables, experiment log, README, tests and a demo API.
