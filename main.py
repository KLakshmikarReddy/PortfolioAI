from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="PortfolioAI API", version="0.1.0")


class PortfolioProfile(BaseModel):
    name: str
    headline: str
    summary: str = ""
    github: HttpUrl | None = None
    linkedin: HttpUrl | None = None


@app.get("/health")
def health():
    return {"status": "ok", "project": "PortfolioAI"}


@app.post("/profile")
def create_profile(profile: PortfolioProfile):
    # Starter endpoint: replace in-memory response with persistent storage.
    return {"status": "accepted", "profile": profile.model_dump(mode="json")}


@app.post("/preview", response_class=HTMLResponse)
def preview(profile: PortfolioProfile):
    # Escape user-provided strings before using them in production HTML.
    from html import escape
    name = escape(profile.name)
    headline = escape(profile.headline)
    summary = escape(profile.summary)
    return f"<main><h1>{name}</h1><h2>{headline}</h2><p>{summary}</p></main>"
