"""Three approaches compared on the same splits, plus a new-layout stress test.
Run: python -m hireiq.experiments"""
import json
import random
import re
from datetime import datetime, timezone
from pathlib import Path
import hashlib

import pandas as pd
import spacy
from spacy.training import Example
from spacy.util import filter_spans

from hireiq.evaluate import FIELDS, ROOT, evaluate
from hireiq.parser import parse_resume

SEED = 42
NER_FIELDS = {"NAME": "gt_name", "SKILL": "gt_skills", "COMPANY": "gt_previous_companies"}
NER_EVAL = ["name", "skills", "previous_companies"]


def clean(t):
    return t.replace("\\n", "\n")


def pretrained(nlp):
    def parse(text):
        doc = nlp(clean(text))
        people = [e.text for e in doc.ents if e.label_ == "PERSON"]
        orgs = list(dict.fromkeys(e.text for e in doc.ents if e.label_ == "ORG"))
        return {"name": people[0] if people else "", "previous_companies": orgs}
    return parse


def train_ner(df, epochs=60):
    random.seed(SEED)
    spacy.util.fix_random_seed(SEED)
    nlp = spacy.blank("en")
    ner = nlp.add_pipe("ner")
    for label in NER_FIELDS:
        ner.add_label(label)
    examples = []
    for _, row in df.iterrows():
        doc = nlp.make_doc(clean(row["raw_text"]))
        spans = []
        for label, col in NER_FIELDS.items():
            values = [row[col]] if label == "NAME" else str(row[col]).split(",")
            for value in values:
                for m in re.finditer(re.escape(value.strip()), doc.text, re.I):
                    span = doc.char_span(*m.span(), label=label, alignment_mode="expand")
                    if span:
                        spans.append(span)
        doc.ents = filter_spans(spans)
        examples.append(Example(nlp.make_doc(doc.text), doc))
    optimizer = nlp.initialize(lambda: examples)
    for _ in range(epochs):
        random.shuffle(examples)
        for eg in examples:
            nlp.update([eg], sgd=optimizer, drop=0.2)

    def parse(text):
        doc = nlp(clean(text))
        got = {l: list(dict.fromkeys(e.text for e in doc.ents if e.label_ == l)) for l in NER_FIELDS}
        return {"name": got["NAME"][0] if got["NAME"] else "",
                "skills": got["SKILL"], "previous_companies": got["COMPANY"]}
    return parse


def main():
    path = ROOT / "data" / "hr_tech_resumes.csv"
    df = pd.read_csv(path)
    dev, test = df.iloc[:10], df.iloc[10:]
    runs = [
        ("E1 pretrained en_core_web_sm", test, pretrained(spacy.load("en_core_web_sm")), ["name", "previous_companies"]),
        ("E2 custom spaCy NER (train R001-R010)", test, train_ner(dev), NER_EVAL),
        ("E3 spaCy matcher + rules", test, parse_resume, FIELDS),
    ]
    stress = ROOT / "data" / "stress_resumes.csv"
    runs.append(("E4 rules on new layouts (stress)", pd.read_csv(stress), parse_resume, FIELDS))

    tables, log = [], []
    for name, data, parse, fields in runs:
        table, errors = evaluate(data, parse, fields)
        print(f"\n== {name} ==\n{table.to_string(index=False)}")
        tables.append(table.assign(experiment=name))
        log.append({"experiment": name, "run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "data_sha256": hashlib.sha256((stress if "stress" in name else path).read_bytes()).hexdigest(),
                    "n_eval": len(data), "seed": SEED, "spacy": spacy.__version__,
                    "settings": "epochs=60, dropout=0.2" if name.startswith("E2") else "defaults",
                    "f1": dict(zip(table.field, table.f1)), "errors": errors})
    out = ROOT / "results"
    pd.concat(tables).to_csv(out / "experiment_metrics.csv", index=False)
    (out / "experiment_log.json").write_text(json.dumps(log, indent=2))


if __name__ == "__main__":
    main()
