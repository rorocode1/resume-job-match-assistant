from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Resume Job Match Assistant")

# Job database
JOB_LIST = [
    {"job": "Software Engineer", "skills": ["Python", "Git", "APIs", "FastAPI"]},
    {"job": "Data Analyst", "skills": ["Python", "SQL", "Pandas", "Excel"]},
    {"job": "Machine Learning Engineer", "skills": ["Python", "TensorFlow", "PyTorch", "ML"]},
    {"job": "Frontend Developer", "skills": ["JavaScript", "React", "CSS", "HTML"]},
]

class Resume(BaseModel):
    name: str
    skills: List[str]

@app.post("/match_jobs/")
def match_jobs(resume: Resume):
    matches = []
    for job in JOB_LIST:
        # Count how many skills match
        score = len(set(resume.skills).intersection(set(job["skills"])))
        matches.append({"job": job["job"], "match_score": score})
    # Sort by highest match score first
    matches = sorted(matches, key=lambda x: x["match_score"], reverse=True)
    return {"matches": matches}
