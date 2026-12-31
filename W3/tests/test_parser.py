from pathlib import Path

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from api import app
from hireiq.evaluate import evaluate
from hireiq.parser import parse_resume

DATA = Path(__file__).resolve().parents[1] / "data" / "hr_tech_resumes.csv"
SAMPLE = "Asha Rao\nasha@example.com | 9876543210\n3 years\nB.Tech IT, Anna University, 2020\nDev at Acme (2020-present)\nSkills: Python, SQL"


def test_sample():
    out = parse_resume(SAMPLE)
    assert out["name"] == "Asha Rao"
    assert out["previous_companies"] == ["Acme"]
    assert out["skills"] == ["Python", "SQL"]


def test_empty():
    assert parse_resume("")["name"] == ""


def test_api():
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.post("/parse-resume", json={"resume_text": SAMPLE}).json()["years_experience"] == 3


@pytest.mark.skipif(not DATA.exists(), reason="client data not present")
def test_acceptance_f1():
    table, _ = evaluate(pd.read_csv(DATA))
    assert (table.f1 > 0.85).all()
