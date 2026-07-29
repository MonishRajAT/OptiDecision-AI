# 🚀 OptiDecision AI

> **AI-Powered Retail Sales Forecasting & Decision Intelligence Platform**

OptiDecision AI is an end-to-end Machine Learning platform that predicts retail product sales using historical business data and provides a scalable backend built with FastAPI and PostgreSQL. The project is being developed into an AI-powered decision intelligence system that will combine machine learning predictions with LLM-generated business insights.

> 🚧 **Project Status:** Under Active Development

---

## ✨ Current Features

- 🤖 Machine Learning-based retail sales prediction
- ⚡ FastAPI REST API backend
- 🗄️ PostgreSQL integration for prediction history
- 📊 Feature engineering pipeline
- 📝 Automatic prediction logging
- 🔍 Prediction history APIs
- 📦 Modular project architecture
- 📖 Interactive Swagger API documentation

---

## 🏗️ Project Architecture

```
OptiDecision-AI/
│
├── backend/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── llm/
│   ├── ml/
│   ├── utils/
│   ├── main.py
│   └── schemas.py
│
├── frontend/
├── notebooks/
├── data/
│
├── pyproject.toml
├── requirements.txt
├── README.md
└── uv.lock
```

---

## 🛠️ Tech Stack

### Backend

- FastAPI
- Pydantic
- SQLAlchemy
- PostgreSQL
- Uvicorn

### Machine Learning

- Python
- Scikit-learn
- Pandas
- NumPy
- Joblib

### Development

- Git
- GitHub
- uv

---

## 🔄 Current API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/predict` | Predict retail sales |
| GET | `/predictions` | Get prediction history |
| GET | `/predictions/{prediction_id}` | Get prediction details |
| DELETE | `/predictions/{prediction_id}` | Delete prediction |

---

## 📊 Machine Learning Model

| Property | Value |
|----------|-------|
| Model | Random Forest Regressor |
| Task | Retail Sales Forecasting |
| Target | Sale Amount |
| Dataset | FreshRetailNet-50K (sampled for training) |

---

## ⚙️ Setup

### Clone Repository

```bash
git clone https://github.com/<your-username>/OptiDecision-AI.git

cd OptiDecision-AI
```

### Create Virtual Environment

```bash
uv venv
```

### Install Dependencies

```bash
uv sync
```

### Configure Environment Variables

Create a `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=optidecision_ai
DB_USER=postgres
DB_PASSWORD=your_password
```

---

## ▶️ Run the Backend

```bash
uv run uvicorn backend.main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 📌 Note About the ML Model

The trained model (`model.joblib`) is **not included** in this repository because it exceeds GitHub's file size limit.

To run predictions locally, place the trained model in:

```
backend/ml/model.joblib
```

---

## 🚧 Upcoming Features

- AI-powered business insights using Groq LLM
- Premium Streamlit dashboard
- Interactive analytics
- Advanced visualizations
- Business recommendations
- Authentication & user management
- Cloud deployment

---

## 📈 Development Progress

- [x] Machine Learning Model
- [x] Feature Engineering
- [x] FastAPI Backend
- [x] PostgreSQL Integration
- [x] Prediction History APIs
- [ ] Groq AI Integration
- [ ] Streamlit Frontend
- [ ] Authentication
- [ ] Deployment

---

## 👨‍💻 Author

**Monish Raj A T**

B.Tech Artificial Intelligence & Machine Learning

---

⭐ If you found this project interesting, consider giving it a star!