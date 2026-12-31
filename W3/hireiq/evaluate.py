"""Score the parser against the gt_* columns. Run: python -m hireiq.evaluate"""
import json
import re
from collections import Counter
from pathlib import Path

import pandas as pd

from hireiq.parser import parse_resume

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["name", "email", "phone", "years_experience", "skills", "education", "previous_companies"]
SPLITS = {"dev (R001-R010)": slice(0, 10), "test (R011-R020)": slice(10, 20), "all 20": slice(0, 20)}


def items(field, value):
    """Turn a value into a bag of comparable items."""
    if field in ("skills", "previous_companies"):
        parts = value if isinstance(value, list) else str(value).split(",")
        return Counter(p.strip().lower() for p in parts if p.strip())
    if field == "education":  # token level, punctuation ignored
        return Counter(re.findall(r"[a-z0-9]+(?:\.[a-z]+)*", str(value).lower()))
    text = "" if value is None else str(value).strip().lower()
    return Counter([text] if text else [])


def prf(pairs):
    """Micro-averaged precision, recall, F1 over (predicted, truth) bags."""
    tp = sum(sum((p & t).values()) for p, t in pairs)
    n_pred = sum(sum(p.values()) for p, _ in pairs)
    n_true = sum(sum(t.values()) for _, t in pairs)
    precision = tp / n_pred if n_pred else 0.0
    recall = tp / n_true if n_true else 0.0
    f1 = 2 * precision * recall / (precision + recall) if tp else 0.0
    return precision, recall, f1


def evaluate(df, parse=parse_resume, fields=FIELDS):
    preds = [parse(t) for t in df["raw_text"]]
    rows, errors = [], []
    for field in fields:
        pairs = []
        for (_, row), pred in zip(df.iterrows(), preds):
            p, t = items(field, pred.get(field)), items(field, row[f"gt_{field}"])
            pairs.append((p, t))
            if p != t:
                errors.append({"resume_id": row["resume_id"], "field": field,
                               "predicted": pred.get(field), "truth": str(row[f"gt_{field}"])})
        precision, recall, f1 = prf(pairs)
        rows.append({"field": field, "precision": precision, "recall": recall, "f1": f1,
                     "exact_match": sum(p == t for p, t in pairs) / len(pairs)})
    return pd.DataFrame(rows).round(3), errors


def main():
    df = pd.read_csv(ROOT / "data" / "hr_tech_resumes.csv")
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    tables = []
    for split, part in SPLITS.items():
        table, errors = evaluate(df.iloc[part])
        print(f"\n== {split} ==\n{table.to_string(index=False)}\nmismatches: {len(errors)}")
        for e in errors:
            print("  ", e)
        tables.append(table.assign(split=split))
    pd.concat(tables).to_csv(out / "metrics.csv", index=False)
    mae = (df["raw_text"].map(lambda t: parse_resume(t)["years_experience"]) - df["gt_years_experience"]).abs().mean()
    print(f"\nyears_experience MAE (all 20): {mae}")
    preds = {r.resume_id: parse_resume(r.raw_text) for r in df.itertuples()}
    (out / "predictions.json").write_text(json.dumps(preds, indent=2))


if __name__ == "__main__":
    main()
