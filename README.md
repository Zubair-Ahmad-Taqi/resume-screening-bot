# 📄 Resume Screening Bot

An AI-powered resume analysis tool built with **Streamlit** and **Google Gemini**. Upload a resume and job description, choose an analysis persona, and get structured feedback on fit score, skill gaps, cover letter generation, and actionable improvement suggestions — all with OpenTelemetry tracing.

---

## ✨ Features

- **Resume Screening** — Overall fit score (0–100%), strengths, weaknesses, and missing keywords
- **Skill Gap Analysis** — Identifies missing technical skills, soft skills, and certifications with importance ratings
- **Candidate Scoring** — TF-IDF cosine similarity scoring + LLM-powered evaluation
- **Cover Letter Generator** — Auto-generates a tailored cover letter based on resume + JD
- **Resume Improvement Suggestions** — Actionable, prioritized rewrite recommendations
- **Multi-Persona Analysis** — Switch between HR Recruiter, Career Coach, and Technical Lead viewpoints
- **Multi-Format Upload** — Accepts PDF, DOCX, and TXT resumes and job descriptions
- **Observability** — OpenTelemetry distributed tracing with Jaeger exporter
- **Configurable AI Provider** — Supports OpenRouter and OpenAI via sidebar settings

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| UI | Streamlit |
| LLM | Google Gemini (primary), OpenRouter (configurable) |
| Resume Parsing | pdfplumber (PDF), python-docx (DOCX) |
| Scoring | scikit-learn (TF-IDF + cosine similarity) |
| Observability | OpenTelemetry + Jaeger |
| Language | Python 3.x |

---

## 📁 Project Structure

```
resume_screening_bot/
├── app.py                      # Streamlit entry point, tracing setup, UI orchestration
├── config.py                   # API provider, key, and model config
├── requirements.txt
├── core/
│   ├── file_reader.py          # PDF/DOCX/TXT text extraction
│   ├── prompts.py              # Persona definitions and prompt templates
│   ├── scoring.py              # TF-IDF cosine similarity scoring
│   ├── skills.py               # Skills extraction utilities
│   └── telemetry.py            # OpenTelemetry tracer + metrics initialization
├── services/
│   ├── gemini_client.py        # Gemini API client
│   ├── llm_client.py           # Generic LLM client (OpenRouter/OpenAI)
│   ├── pdf_utils.py            # PDF utility helpers
│   └── workflow.py             # Core AI workflows (screening, gap analysis, etc.)
└── ui/
    ├── layout.py               # Sidebar config, document input panels, results display
    └── __init__.py
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey) (free tier available)
- Optional: [Jaeger](https://www.jaegertracing.io/docs/latest/getting-started/) for tracing (runs on `localhost:6831`)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/resume-screening-bot.git
cd resume-screening-bot

# 2. Create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API key
# Edit config.py and set your Gemini API key,
# or use the sidebar in the app to set it at runtime
```

### Running the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

### Optional: Run Jaeger for Tracing

```bash
docker run -d --name jaeger \
  -p 6831:6831/udp \
  -p 16686:16686 \
  jaegertracing/all-in-one:latest
```

Then open `http://localhost:16686` to view traces.

---

## ⚙️ Configuration

### `config.py`

```python
API_KIND = "OpenRouter"           # "OpenRouter" or "OpenAI"
API_KEY = "your_api_key_here"     # Replace with your actual key
MODEL_NAME = "qwen/qwen3-coder:free"
```

You can also configure the provider, API key, and model live from the app's sidebar without restarting.

---

## 🎭 Analysis Personas

| Persona | Tone | Focus |
|---------|------|-------|
| HR Recruiter | Professional | Screen for qualifications, highlight gaps |
| Career Coach | Supportive | Tailor resume, suggest improvements |
| Technical Lead | Technical | Check depth, suggest interview tasks |

---

## 💡 How It Works

```
Upload Resume + Job Description (PDF/DOCX/TXT)
             ↓
Text Extraction (pdfplumber / python-docx)
             ↓
TF-IDF Cosine Similarity Score (local, instant)
             ↓
LLM Workflow (Gemini API)
   ├── Resume Screening (fit score, strengths, gaps)
   ├── Skill Gap Analysis (missing skills by category)
   ├── Candidate Scoring (detailed evaluation)
   ├── Cover Letter Generation
   └── Resume Improvement Suggestions
             ↓
Structured Results Displayed in Streamlit UI
             ↓
OpenTelemetry Spans Exported to Jaeger
```

---

## 📸 Screenshots

> _Add screenshots of the analysis results UI here_

---

## 📄 License

[MIT](LICENSE)

---

## 👤 Author

**Zubair** — Junior AI Engineer  
[GitHub](https://github.com/YOUR_USERNAME) · [LinkedIn](https://linkedin.com/in/YOUR_PROFILE)
