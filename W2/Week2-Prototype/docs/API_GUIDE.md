# API quick guide
Start: `uvicorn app:app --reload` then open `http://127.0.0.1:8000/docs`.

- `GET /health` service health
- `GET /job-descriptions` list sample JDs
- `POST /parse-resume` body `{"resume_text":"..."}`
- `POST /match-resume` body `{"resume_text":"...", "jd_id":"JD001"}`
- `POST /parse-file` multipart file `.txt`, `.docx`, `.pdf` (text PDF only)

Example PowerShell request:
```powershell
$body = @{ resume_text = (Get-Content .\demo_samples\HIR011_sample_resume.txt -Raw); jd_id = 'JD001' } | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:8000/match-resume -Method Post -ContentType 'application/json' -Body $body
```
