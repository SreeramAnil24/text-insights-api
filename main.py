from fastapi import FastAPI
from pydantic import BaseModel
from analyzer import word_count, top_keywords, sentiment

app = FastAPI()

class TextIn(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(body: TextIn):
    return {
        "word_count": word_count(body.text),
        "top_keywords": top_keywords(body.text),
        "sentiment": sentiment(body.text),
    }