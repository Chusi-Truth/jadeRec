from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

from app.recommender import Recommender


class RecommendRequest(BaseModel):
    desire: Optional[str] = "wealth"
    profession: Optional[str] = ""


class RecommendResponse(BaseModel):
    desire: str
    profession: str
    recommendations: list
    note: str


app = FastAPI(title="Jade Recommender", version="0.1")


@app.post("/recommend", response_model=RecommendResponse)
def recommend(req: RecommendRequest):
    return Recommender.recommend(req.desire, req.profession)


@app.get("/health")
def health():
    return {"status": "ok"}
