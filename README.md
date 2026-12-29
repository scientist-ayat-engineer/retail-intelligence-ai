# 🛍️ Retail Intelligence AI
![CI](https://github.com/scientistayat-engineer/retail-intelligence-ai/actions/workflows/ci.yml/badge.svg)

Five AI agents that analyze sales, classify customer reviews and answer policy questions with sources.

**Live demo:** PASTE_VERCEL_LINK
**Code:** https://github.com/scientistayat-engineer/retail-intelligence-ai

## What makes it different
- Policy answers show their source chunk
- Questions without supporting documents are not answered by guesswork
- Animated dashboard with product health gauge and defect what-if slider
- Ctrl+K command search
- Automated tests on every push

## Results (Jan–Jun 2026)
| Metric | Value |
|---|---|
| Net revenue | PKR 96.5 million |
| Top product | Cooler |
| Highest defect rate | Earbuds (8.79%) |
| Reviews classified | 1,200 |

## Architecture
```mermaid
flowchart TD
  U[User] --> W[Web UI] --> A[FastAPI] --> M[Manager Agent]
  M --> D[Data Analyst] --> O[(Orders)]
  M --> C[Classification] --> R[(Reviews)]
  M --> K[Knowledge / RAG] --> P[(Policy documents)]
  M --> X[Recommendation] --> K
```

## Tech stack
Python, FastAPI, pandas, ChromaDB (local), TF-IDF search (Vercel), Groq, HTML/CSS/JS, GitHub Actions, Vercel

## Run locally
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-local.txt
python scripts/generate_outputs.py
uvicorn index:app --reload
```
Optional: set `GROQ_API_KEY` for natural-language answers.

## Screenshots
![Home](screenshots/home.png)
![Dashboard](screenshots/dashboard.png)
![AI agents](screenshots/chat.png)
![CI/CD](screenshots/cicd.png)

## Method
Reviews are classified with keyword rules. Revenue counts completed orders only, after discount.