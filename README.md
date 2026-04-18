# 🏦 IASW Project -- Intelligent Automated Service Workflow

An AI-powered workflow system that automates document processing,
validation, and decision-making using LangGraph + LLM + OCR.

## 🚀 Features

-   Document ingestion
-   OCR-based document extraction (Tesseract)
-   LLM-powered structured data extraction
-   LangGraph orchestration
-   Validation & confidence scoring
-   Decision-making system
  - Human-in-the-loop approval
-   Streamlit frontend
-   FastAPI backend

## 📁 Project Structure
```
IASW_Project/
│
├── backend/ # Backend logic (FastAPI + AI agents)
│ ├── agents/ # AI agents (OCR, LLM, validation, etc.)
│ ├── db/ # Database models & connection
│ ├── graph/ # LangGraph workflow definition
│ ├── schemas/ # Request/response schemas
│ ├── services/ # External or mock services
│ ├── utils/ # Config, logging, helpers
│ └── main.py # FastAPI entry point
│
├── frontend/ # Streamlit UI
│ ├── components/ # UI components & API client
│ ├── pages/ # App pages (Intake, Checker)
│ ├── utils/ # Frontend helpers
│ └── app.py # Streamlit entry point
│
├── data/ # Sample documents
├── uploads/ # User uploaded files
├── .env # Environment variables
├── requirements.txt # Python dependencies
├── README.md # Project documentation
└── iasw.db # SQLite database
````
## 🧠 Tech Stack

| Layer | Technology |
|------|-----------|
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Orchestration | LangGraph |
| LLM | Groq / GPT |
| OCR | Tesseract |
| Database | SQLite |
| Language | Python |

## ⚙️ Setup Instructions
### 1️. Clone Repository
```bash
git clone https://github.com/rajkumard2308/IASW-Project----Intelligent-Automated-Service-Workflow.git
cd IASW-Project----Intelligent-Automated-Service-Workflow
```

### 2. Create Virtual Environment
```bash
python -m venv .venv

Activate:

Windows:
.venv\Scripts\activate
Mac/Linux:
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```
### 5. Add .env File
```bash
GROQ_API_KEY=your_api_key_here
LANGCHAIN_API_KEY=your_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=IASW
DATABASE_URL=sqlite:///./iasw.db
```
### 6. Run Backend
```bash
uvicorn backend.main:app --reload
```
### 7. Run Frontend
```bash
streamlit run frontend/app.py
```
## 🔄 Workflow

Upload → OCR → LLM → Validation → Decision

## 🚫 .gitignore

.venv/ **pycache**/ .env \*.db uploads/

## 📦 Generate Requirements

pip freeze \> requirements.txt

## 👨‍💻 Author

RajKumar
