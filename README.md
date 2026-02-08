# 🏥 CliniSight AI - Medical Diagnosis Assistant

An AI-powered medical diagnosis application that analyzes symptoms and provides preliminary health assessments backed by PubMed research.

![CliniSight AI](https://img.shields.io/badge/CliniSight-AI-6366F1?style=for-the-badge&logo=medical&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=flat-square&logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Latest-FF6F00?style=flat-square)

## ✨ Features

- 🔍 **Symptom Extraction** - Detects 60+ medical symptoms from natural language descriptions
- 🧠 **AI Diagnosis** - Generates preliminary assessments using Qwen LLM
- 📚 **PubMed Integration** - Fetches relevant medical research articles
- 📝 **Research Summary** - Summarizes medical literature for easy understanding
- 🎨 **Modern UI** - Beautiful glassmorphism design with animations
- 🔌 **MCP Support** - Model Context Protocol for AI assistant integration

## 📁 Project Structure

```
Medical_Diagnosis_App/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI entry point
│   │   ├── config.py            # Configuration management
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py       # Pydantic models
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── llm_service.py   # Centralized LLM
│   │   │   ├── symptom_service.py
│   │   │   ├── diagnosis_service.py
│   │   │   ├── pubmed_service.py
│   │   │   └── summarizer_service.py
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── diagnosis.py     # API routes
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── mcp_tool.py                  # MCP integration
└── README.md
```

## 🚀 Quick Start

### 1. Clone and Navigate
```bash
cd Medical_Diagnosis_App
```

### 2. Set Up Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy example env file
copy .env.example .env

# Edit .env and add your HuggingFace API token
# HUGGINGFACEHUB_API_TOKEN=your_token_here
```

### 5. Run the Application
```bash
# From backend directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 6. Access the App
- **Frontend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/diagnosis` | Analyze symptoms and get diagnosis |
| GET | `/api/symptoms` | List all recognized symptoms |
| GET | `/api/health` | Health check |

### Example Request
```bash
curl -X POST http://localhost:8000/api/diagnosis \
  -H "Content-Type: application/json" \
  -d '{"description": "I have a headache and fever for 2 days"}'
```

## 🎨 UI Preview

The application features a modern, premium design with:
- 🌊 Glassmorphism effects
- ✨ Animated backgrounds
- 🎯 Responsive layout
- 🌙 Dark mode theme
- 💫 Micro-animations

## 🔧 Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `HUGGINGFACEHUB_API_TOKEN` | HuggingFace API token | Required |
| `LLM_MODEL` | LLM model ID | `Qwen/Qwen2.5-7B-Instruct` |
| `LLM_TEMPERATURE` | Response creativity | `0.1` |
| `PUBMED_MAX_RESULTS` | Max articles to fetch | `3` |
| `DEBUG` | Debug mode | `False` |

## ⚠️ Disclaimer

**This is an AI-assisted preliminary assessment tool.** The information provided is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider.

## 📄 License

MIT License - Feel free to use and modify for your projects.

---

Built with ❤️ using FastAPI, LangChain, and modern web technologies.
