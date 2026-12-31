<div align="center">

# 🛍️ NEXORA Retail Intelligence

### Your business, understood at every layer

**A multi-agent AI system for sales analysis, review classification and cited policy answers**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F61?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)

![CI](https://github.com/scientistayat-engineer/retail-intelligence-ai/actions/workflows/ci.yml/badge.svg)

[🚀 Live Demo](https://retail-intelligence-ai-delta.vercel.app) •
[💻 Source Code](https://github.com/scientistayat-engineer/retail-intelligence-ai) •
[⚙️ CI Runs](https://github.com/scientistayat-engineer/retail-intelligence-ai/actions)

![Home](screenshots/home.png)

</div>

---

## 📌 Problem
A retail company operating across Pakistan needs one system to analyze sales, classify customer feedback, retrieve company policies and recommend actions.

## ✨ Features
- 📊 Animated dashboard with revenue, product and review insights
- 🤖 Five cooperating AI agents
- 📚 Policy answers with source references
- 🛑 Says so when the documents do not have enough information
- 🏷️ 1,200 reviews classified into five categories
- 🔍 Ctrl+K command search
- ⚙️ Tests on every push and automatic deployment

## 🤖 Agents
| Agent | Responsibility |
|---|---|
| 👤 Manager | Understands the question and delegates it |
| 📊 Data Analyst | Calculates sales metrics |
| 🏷️ Classification | Finds complaint patterns |
| 📚 Knowledge | Retrieves policies using RAG |
| 💡 Recommendation | Combines findings into actions |

## 🏗️ Architecture
```mermaid
flowchart TD
  U[User] --> W[Web Dashboard] --> A[FastAPI] --> M[Manager Agent]
  M --> D[Data Analyst] --> O[(Orders and Products)]
  M --> C[Classification] --> R[(Reviews)]
  M --> K[Knowledge Agent] --> V[(Policy Index)]
  M --> X[Recommendation] --> K
```

## 📈 Key Results (January to June 2026)
| Metric | Value |
|---|---|
| Net revenue | PKR 96.5 million |
| Orders after removing duplicates | 5,000 |
| Customer reviews | 1,200 |
| Highest revenue product | Cooler, PKR 24.51M |
| Highest defect complaint rate | Earbuds, 8.79% |

**Top 5 products:** Cooler, Air Fryer, Headphones, Fan, Webcam

| Review category | Count |
|---|---|
| Positive Feedback | 639 |
| Delivery | 190 |
| Product Defect | 184 |
| Billing | 102 |
| Order Fulfillment | 85 |

## 📊 Visualizations
| Monthly revenue | Defect rate |
|---|---|
| ![Monthly](outputs/monthly_revenue.png) | ![Defects](outputs/defect_rate.png) |

## 📸 Screenshots
| Dashboard | AI Agents |
|---|---|
| ![Dashboard](screenshots/dashboard.png) | ![Chat](screenshots/chat.png) |

## ⚙️ CI/CD
GitHub Actions runs the API tests on every push to `main`. Vercel deploys `main` automatically.

| CI job | Workflow runs |
|---|---|
| ![CI](screenshots/cicd.png) | ![Runs](screenshots/runs.png) |

## 🚀 Run Locally
```bash
git clone https://github.com/scientistayat-engineer/retail-intelligence-ai.git
cd retail-intelligence-ai
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements-local.txt
python scripts/generate_outputs.py
uvicorn index:app --reload
```
Open `http://127.0.0.1:8000`. For natural-language answers, set the `GROQ_API_KEY` environment variable.

## 💬 Try Asking
- What is the total revenue of the company?
- Which city has the highest sales?
- Which product has the highest defect complaint rate?
- What is the warranty period for earbuds?
- Which products should management investigate first?

## 🔌 API
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/data` | Dashboard data |
| POST | `/api/ask` | Ask the agents |
| GET | `/api/reviews.csv` | Download classified reviews |

## 📁 Structure
```
├── backend/          agents and services
├── frontend/         HTML, CSS, JavaScript
├── data/             CSV files and policy documents
├── outputs/          predictions and charts
├── scripts/          output generator
├── tests/            API tests
├── .github/workflows CI pipeline
└── index.py          app entrypoint
```

## 🧠 Method and Limitations
- Reviews are classified with keyword rules, not a trained model. New wording may be missed.
- Keywords were refined using `examples.csv`, so it is not an independent accuracy test.
- Only completed orders count as revenue, after discounts.
- Local runs use ChromaDB. The Vercel version uses a lighter TF-IDF search.
- All data and policies are synthetic.

---

<div align="center">

**Developed by Anushay Ayat**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/scientistayat-engineer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/anushay-ayat-adnan-7732663a7)

⭐ If you like this project, give it a star

</div>