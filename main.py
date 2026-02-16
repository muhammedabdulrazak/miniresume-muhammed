from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import date
import uuid

app = FastAPI(title="Mini Resume Management API")

# In-memory storage
candidates_db = {}


# -----------------------------
# Models
# -----------------------------

class CandidateResponse(BaseModel):
    id: str
    full_name: str
    dob: date
    contact_number: str
    contact_address: str
    education_qualification: str
    graduation_year: int
    years_of_experience: float
    skill_set: List[str]
    resume_filename: str


# -----------------------------
# Health Check
# -----------------------------

@app.get("/health", status_code=200)
def health_check():
    return {"status": "API is running"}


# -----------------------------
# Upload Resume
# -----------------------------

@app.post("/candidates", status_code=201)
async def create_candidate(
    full_name: str = Form(...),
    dob: date = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: float = Form(...),
    skill_set: str = Form(...),  # comma separated
    resume: UploadFile = File(...)
):
    if not resume.filename.endswith((".pdf", ".doc", ".docx")):
        raise HTTPException(status_code=400, detail="Only PDF/DOC/DOCX allowed")

    candidate_id = str(uuid.uuid4())

    candidate_data = {
        "id": candidate_id,
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "contact_address": contact_address,
        "education_qualification": education_qualification,
        "graduation_year": graduation_year,
        "years_of_experience": years_of_experience,
        "skill_set": [skill.strip() for skill in skill_set.split(",")],
        "resume_filename": resume.filename
    }

    candidates_db[candidate_id] = candidate_data

    return JSONResponse(status_code=201, content={
        "message": "Candidate created successfully",
        "candidate_id": candidate_id
    })


# -----------------------------
# List Candidates (with filters)
# -----------------------------

@app.get("/candidates", response_model=List[CandidateResponse])
def list_candidates(
    skill: Optional[str] = None,
    experience: Optional[float] = None,
    graduation_year: Optional[int] = None
):
    results = list(candidates_db.values())

    if skill:
        results = [
            c for c in results
            if skill.lower() in [s.lower() for s in c["skill_set"]]
        ]

    if experience is not None:
        results = [
            c for c in results
            if c["years_of_experience"] >= experience
        ]

    if graduation_year:
        results = [
            c for c in results
            if c["graduation_year"] == graduation_year
        ]

    return results


# -----------------------------
# Get Candidate by ID
# -----------------------------

@app.get("/candidates/{candidate_id}", response_model=CandidateResponse)
def get_candidate(candidate_id: str):
    candidate = candidates_db.get(candidate_id)

    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    return candidate


# -----------------------------
# Delete Candidate
# -----------------------------

@app.delete("/candidates/{candidate_id}", status_code=200)
def delete_candidate(candidate_id: str):
    if candidate_id not in candidates_db:
        raise HTTPException(status_code=404, detail="Candidate not found")

    del candidates_db[candidate_id]

    return {"message": "Candidate deleted successfully"}
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "API working"}
