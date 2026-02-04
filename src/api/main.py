"""
FastAPI Backend for AAI Project.
Handles analysis requests and history retrieval.
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from src.database import models
from src.modes.manager import ModeManager
from src.scoring.engine import ScoringEngine

# Initialize DB
models.Base.metadata.create_all(bind=models.engine)

app = FastAPI(title="AAI Analysis API")

# Allow CORS for Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get DB session
def get_db():
    db = models.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Request Model
class AnalysisRequest(BaseModel):
    target_text: str
    reference_texts: Optional[List[str]] = None

# Response Model (simplified for history)
class SubmissionOut(BaseModel):
    id: int
    timestamp: str
    raw_text_snippet: str
    integrity_score: float
    risk_category: str
    
    class Config:
        orm_mode = True

# Initialize Engines
mode_manager = ModeManager()
scoring_engine = ScoringEngine()

@app.post("/analyze")
def analyze_text(request: AnalysisRequest, db: Session = Depends(get_db)):
    """
    Analyzes the integrity of the submitted text.
    """
    if not request.target_text.strip():
        raise HTTPException(status_code=400, detail="Target text cannot be empty.")

    # 1. Select Mode
    mode = mode_manager.select_mode(
        target_text=request.target_text,
        reference_texts=request.reference_texts
    )
    
    # 2. Execute Analysis
    # Note: We aren't passing specific author profile logic yet, just raw text analysis
    analysis_results = mode_manager.execute_mode(mode, request.target_text)
    
    # 3. Score
    score = scoring_engine.calculate_integrity_score(analysis_results)
    risk = scoring_engine._map_score_to_risk(score)
    explanations = scoring_engine.generate_explanations(analysis_results)
    
    # 4. Save to DB
    submission = models.Submission(
        raw_text_snippet=request.target_text[:500],
        integrity_score=score,
        risk_category=risk
    )
    db.add(submission)
    db.commit()
    db.refresh(submission)
    
    # 5. Return Response
    return {
        "id": submission.id,
        "mode": mode,
        "integrity_score": score,
        "risk_category": risk,
        "explanations": explanations,
        "detailed_results": analysis_results
    }

@app.get("/history", response_model=List[SubmissionOut])
def get_history(limit: int = 10, db: Session = Depends(get_db)):
    """
    Retrieves the last N analyzed submissions.
    """
    submissions = db.query(models.Submission).order_by(models.Submission.timestamp.desc()).limit(limit).all()
    # Manual mapping to string timestamp if needed, or rely on Pydantic's datetime handling
    return [
        SubmissionOut(
            id=s.id,
            timestamp=str(s.timestamp),
            raw_text_snippet=s.raw_text_snippet,
            integrity_score=s.integrity_score,
            risk_category=s.risk_category
        )
        for s in submissions
    ]
