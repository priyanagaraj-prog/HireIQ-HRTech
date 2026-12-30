from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from src.parser import parse_resume
from src.scorer import score_resume
import pandas as pd
from pathlib import Path

app = FastAPI(title="HireIQ Resume Intelligence API", version="1.0.0", description="Prototype for resume extraction and explainable JD matching. Human review is required.")
DATA = Path(__file__).parent / "data"
JOBS = pd.read_csv(DATA / "hr_tech_jd_samples.csv").fillna("").to_dict(orient="records")
class ParseRequest(BaseModel): resume_text: str = Field(min_length=10)
class MatchRequest(BaseModel): resume_text: str = Field(min_length=10); jd_id: str
@app.get("/health")
def health(): return {"status":"ok", "service":"HireIQ Resume Intelligence API"}
@app.get("/job-descriptions")
def jobs(): return JOBS
@app.post("/parse-resume")
def parse_endpoint(body: ParseRequest):
    try: return {"parsed_resume": parse_resume(body.resume_text)}
    except ValueError as e: raise HTTPException(400, str(e))
@app.post("/match-resume")
def match_endpoint(body: MatchRequest):
    job = next((j for j in JOBS if j['jd_id'] == body.jd_id), None)
    if not job: raise HTTPException(404, "Unknown jd_id. Use GET /job-descriptions.")
    parsed = parse_resume(body.resume_text)
    return {"parsed_resume":parsed, "job": {"jd_id":job['jd_id'],"job_title":job['job_title']}, **score_resume(parsed,job)}
@app.post("/parse-file")
async def parse_file(file: UploadFile = File(...)):
    name=(file.filename or '').lower()
    raw=await file.read()
    if len(raw)>2_000_000: raise HTTPException(413,"File exceeds 2 MB prototype limit")
    if name.endswith('.txt'): text=raw.decode('utf-8',errors='replace')
    elif name.endswith('.docx'):
        try:
            from docx import Document
            import io
            doc=Document(io.BytesIO(raw)); text='\n'.join(p.text for p in doc.paragraphs)
        except Exception as e: raise HTTPException(400,f"Could not read DOCX: {e}")
    elif name.endswith('.pdf'):
        try:
            import io
            from pypdf import PdfReader
            text='\n'.join(p.extract_text() or '' for p in PdfReader(io.BytesIO(raw)).pages)
        except Exception as e: raise HTTPException(400,f"Could not read PDF: {e}")
    else: raise HTTPException(415,"Supported formats: .txt, .docx, .pdf (text-based PDF only)")
    if not text.strip(): raise HTTPException(400,"No extractable text found; scanned PDFs/OCR are not supported in this prototype")
    return {"filename":file.filename,"parsed_resume":parse_resume(text)}
