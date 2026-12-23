
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

import joblib
import re
from pathlib import Path
from backend.github_service import fetch_commits
from backend.release_notes import generate_release_notes

app = FastAPI(
    title="AI Changelog Generator API",
    description="ML-based Git Commit Classification API",
    version="1.0"
)

# Enable frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Load trained ML model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "commit_classifier.pkl"

model = joblib.load(MODEL_PATH)


class CommitRequest(BaseModel):
    commit_message: str


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text


@app.get("/")
def home():
    return {
        "message": "AI Changelog Generator API is running!"
    }


@app.post("/predict")

def predict_commit(request: CommitRequest):

    message = preprocess_text(request.commit_message)

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    confidence = max(probabilities) * 100

    return {
        "commit_message": request.commit_message,
        "predicted_category": prediction,
        "confidence": round(float(confidence), 2)
    }
@app.get("/github/{owner}/{repo}")
def get_github_commits(owner: str, repo: str):
    try:
        commits = fetch_commits(owner, repo)

        results = []

        for commit in commits:
            message = preprocess_text(commit["message"])
            prediction = model.predict([message])[0]

            results.append({
                "message": commit["message"],
                "author": commit["author"],
                "date": commit["date"],
                "category": prediction
            })

        return {
            "repository": f"{owner}/{repo}",
            "total_commits": len(results),
            "commits": results
        }

    except Exception as error:
        return {"error": str(error)}


@app.get("/release-notes/{owner}/{repo}")
def create_release_notes(owner: str, repo: str):
    try:
        commits = fetch_commits(owner, repo)

        classified_commits = []

        for commit in commits:
            message = preprocess_text(commit["message"])
            prediction = model.predict([message])[0]

            classified_commits.append({
                "message": commit["message"],
                "category": prediction
            })

        notes = generate_release_notes(classified_commits)

        return {
            "repository": f"{owner}/{repo}",
            "total_commits": len(classified_commits),
            "release_notes": notes
        }

    except Exception as error:
        return {"error": str(error)}