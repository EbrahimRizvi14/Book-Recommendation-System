from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.recommendation_system.recommender import recommend
from backend.recommendation_system.vectorizer import (
    compute_similarity,
    create_feature,
    create_tfidf_matrix,
)


BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DATA_PATH = BASE_DIR / "data" / "books_toscrape.csv"
FRONTEND_DIR = PROJECT_DIR / "frontend"


def load_recommendation_data():
    df = create_feature(pd.read_csv(DATA_PATH))
    tfidf_matrix = create_tfidf_matrix(df)
    similarity = compute_similarity(tfidf_matrix)
    return df, similarity


app = FastAPI(title="Book Recommendation System")
books_df, similarity_matrix = load_recommendation_data()

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
async def read_index():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/api/recommend")
async def get_recommendations(title: str, top_n: int = 5):
    clean_title = title.strip()
    if not clean_title:
        raise HTTPException(status_code=400, detail="Please provide a book title.")

    results = recommend(clean_title, books_df, similarity_matrix, top_n=top_n)
    if results == ["book not found"]:
        raise HTTPException(status_code=404, detail="Book not found.")

    return {"title": clean_title, "recommendations": results}
