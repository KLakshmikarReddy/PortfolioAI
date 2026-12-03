# PortfolioAI — AI-Powered Portfolio Builder

> Repository starter scaffold. This version accepts structured profile data and renders a basic portfolio page. Resume parsing, RAG, and LLM personalization are future milestones, not completed features.

## Overview
PortfolioAI is intended to transform a student's resume and professional profile into a personalized portfolio website.

## Planned stack
- Python, FastAPI
- JSON-based profile schema
- React/Next.js frontend (planned)
- Optional LLM and RAG layer (planned)

## Current repository status
This starter provides a FastAPI endpoint that validates structured profile information and a simple HTML preview endpoint. It does **not** parse PDF resumes or use an LLM/RAG pipeline yet.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Suggested next milestones
1. Add resume PDF/DOCX extraction and field validation.
2. Add editable profile sections and template selection.
3. Generate portfolio pages from structured JSON.
4. Add optional LLM-assisted content suggestions.
5. Add preview, export, deployment, and tests.

## Configuration
Copy `.env.example` to `.env` if adding external services. Never commit API keys or secrets.

## Resume accuracy
Describe only the features you have personally implemented, tested, and can explain in an interview.
