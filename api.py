from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.predict import summarize

app = FastAPI(title="Text Summarizer API")


class SummarizeRequest(BaseModel):
    text: str
    max_len: int = 100


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/summarize")
def api_summarize(req: SummarizeRequest):
    words = len(req.text.split())
    if words < 50:
        raise HTTPException(status_code=400, detail="Please enter at least 50 words.")
    summary = summarize(req.text, max_len=req.max_len)
    return {"summary": summary, "input_words": words}


# Serve the built React site (exists after "npm run build")
DIST = Path("frontend/dist")
if DIST.exists():
    app.mount("/assets", StaticFiles(directory=DIST / "assets"), name="assets")

    @app.get("/{full_path:path}")
    def spa(full_path: str):
        return FileResponse(DIST / "index.html")