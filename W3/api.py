"""Demo API. Run: uvicorn api:app --reload, then open http://127.0.0.1:8000/docs"""
from fastapi import FastAPI
from pydantic import BaseModel, Field

from hireiq.parser import parse_resume

app = FastAPI(title="HireIQ Resume Parser", version="1.0")


class Resume(BaseModel):
    resume_text: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/parse-resume")
def parse(resume: Resume):
    return parse_resume(resume.resume_text)
