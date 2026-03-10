# 🤖 AI Resume Tailoring Engine (ATS-Optimized)

An intelligent resume generator that takes your master profile and a job description, then produces a perfectly tailored, ATS-optimized resume — all in **a single API call**.

Built with **Python**, **Google Gemini 2.5**, **Jinja2**, and **pdfkit**.

---

## ✨ Features

- **Single API Call Architecture** — Keywords, matching, and resume generation happen in one Gemini call
- **Token-Efficient** — Profile compression reduces ~3k tokens to ~800 tokens before sending
- **ATS-Optimized** — Clean single-column format, no graphics, proper keyword alignment
- **PDF Export** — Generates print-ready PDFs via `wkhtmltopdf` with Jinja2 HTML templates
- **ATS Match Report** — Shows match score, matched/missing keywords, and project relevance ranking
- **Anti-Hallucination** — AI uses ONLY data from your master profile, never invents skills or experience
- **Model Fallback Chain** — Automatically falls back between Gemini models on rate limits

---

## 📁 Project Structure

```
ai-resume-agent/
│
├── generate.py                  # CLI entry point — run this to generate resumes
├── test_pipeline.py             # Automated test script with sample job descriptions
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (GEMINI_API_KEY)
│
├── config/                      # Configuration layer
│   ├── settings.py              # App settings (paths, env vars)
│   └── gemini_config.py         # Gemini API configuration
│
├── ai/                          # AI layer
│   └── gemini_client.py         # Gemini API client with model fallback chain
│
├── core/                        # Core business logic
│   ├── profile_loader.py        # Loads master_profile.json
│   ├── profile_compressor.py    # Compresses profile JSON into token-efficient text
│   ├── job_parser.py            # Parses job descriptions via Gemini (legacy, kept for API)
│   ├── keyword_matcher.py       # Matches job keywords vs profile skills (legacy, kept for API)
│   └── resume_builder.py        # Builds resume via Gemini (legacy, kept for API)
│
├── services/                    # Service layer (orchestration)
│   ├── resume_service.py        # Main pipeline — single-call resume generation
│   └── ats_optimizer.py         # Post-processing: whitespace fixes, code fence removal
│
├── prompts/                     # AI prompt templates
│   ├── unified_prompt.txt       # Single-call prompt (keywords + matching + resume)
│   ├── resume_generation_prompt.txt   # Resume-only prompt (legacy)
│   ├── keyword_extraction_prompt.txt  # Keyword extraction prompt (legacy)
│   └── cover_letter_prompt.txt        # Cover letter prompt (future use)
│
├── data/                        # Data layer
│   ├── master_profile.json      # Your complete profile (skills, experience, projects)
│   └── resume_templates/
│       └── ats_template.html    # Jinja2 HTML template for PDF styling
│
├── utils/                       # Utilities
│   ├── pdf_exporter.py          # Markdown → HTML → PDF conversion
│   └── logger.py                # Structured logging with request IDs
│
├── api/                         # API layer
│   └── main.py                  # FastAPI endpoint for resume generation
│
└── outputs/                     # Generated output files
    └── resumes/                 # PDFs and ATS reports land here
```

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Your API Key
Create a `.env` file:
```
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

### 3. Install wkhtmltopdf (for PDF generation)
Download from [wkhtmltopdf.org/downloads.html](https://wkhtmltopdf.org/downloads.html) and install. The app auto-detects it at `C:\Program Files\wkhtmltopdf\bin\`.

### 4. Edit Your Profile
Open `data/master_profile.json` and fill in your real experience, skills, projects, and education.

### 5. Generate a Resume
```bash
# Save any job description to a .txt file, then:
python generate.py your_job_description.txt
```

---

## 📊 Sample Output

```
=======================================================
          RESUME GENERATION COMPLETE
=======================================================
  Status:        success
  Role Detected: Data Analyst
  Output File:   outputs/resumes/resume_e9d2d71e.pdf
  API Calls:     1 (optimized)
=======================================================

-------------------------------------------------------
          ATS MATCH SCORE REPORT
-------------------------------------------------------

  ATS Match Score: 68.42%
  [████████████████████░░░░░░░░░░]

  Matched Keywords (13):
    ✓ cognos
    ✓ data visualization
    ✓ eda
    ✓ excel
    ✓ looker studio
    ✓ pandas
    ✓ python
    ✓ sql
    ...

  Missing Keywords (6):
    ✗ etl
    ✗ power bi
    ✗ scikit-learn
    ✗ tableau
    ...

  Project Relevance Order:
    1. Fast and Curious Car Analysis
    2. Hybrid GenAI Transaction Categorization
    3. TIET Loop
-------------------------------------------------------
```

---

## 🔧 How Each File Works

### Entry Points

| File | Purpose |
|---|---|
| **`generate.py`** | CLI tool. Reads a `.txt` job description, runs the pipeline, prints the ATS Match Report, saves a PDF + `_ats_report.txt` alongside it. |
| **`test_pipeline.py`** | Runs the pipeline against 3 hardcoded sample job descriptions (Software Engineer, Data Analyst, AI Engineer) for quick validation. |
| **`api/main.py`** | FastAPI server with a `POST /generate-resume` endpoint. Accepts a job description string and returns the generated resume + match data as JSON. |

### Configuration

| File | Purpose |
|---|---|
| **`config/settings.py`** | Loads environment variables (like `GEMINI_API_KEY`) using `pydantic-settings`. Defines paths for `DATA_DIR` and `OUTPUT_DIR`. |
| **`config/gemini_config.py`** | Configures the Gemini SDK with your API key and sets generation parameters (temperature, top_p, top_k). |
| **`.env`** | Stores the `GEMINI_API_KEY` environment variable. |

### AI Layer

| File | Purpose |
|---|---|
| **`ai/gemini_client.py`** | The core Gemini client. Maintains a **model fallback chain** (`gemini-2.5-flash` → `gemini-2.0-flash`). On rate limits, automatically tries the next model or waits 60s and retries. Exposes `generate_resume()`, `extract_keywords()`, and `generate_cover_letter()` methods. |

### Core Logic

| File | Purpose |
|---|---|
| **`core/profile_loader.py`** | Reads and parses `data/master_profile.json` into a Python dict. |
| **`core/profile_compressor.py`** | **Token optimization.** Converts the full JSON profile (~3k tokens) into a compact text format (~800 tokens) before sending to Gemini. Groups skills, flattens experience bullets, and compresses project entries into single-line summaries. |
| **`core/job_parser.py`** | Sends a job description to Gemini and extracts structured data (role title, required skills, preferred skills, responsibilities) as JSON. *(Legacy — now handled by the unified prompt.)* |
| **`core/keyword_matcher.py`** | Compares extracted job keywords against the master profile's skill categories. Scores and ranks projects by skill overlap with the job description. *(Legacy — now handled by the unified prompt.)* |
| **`core/resume_builder.py`** | Sends the job description + profile to Gemini with the resume generation prompt and returns raw markdown. *(Legacy — now handled by the unified prompt.)* |

### Service Layer

| File | Purpose |
|---|---|
| **`services/resume_service.py`** | **The main orchestrator.** Loads the profile → compresses it → sends a single Gemini call with the unified prompt → parses the structured response (analysis JSON + resume markdown) → runs ATS optimization → exports to PDF. Returns match score, matched/missing keywords, project order, and the output file path. |
| **`services/ats_optimizer.py`** | Post-processes the AI-generated markdown: strips code fences, fixes whitespace bugs (e.g. "IBMCognos" → "IBM Cognos"), removes emojis, normalizes bullet points, and strips markdown tables. |

### Prompts

| File | Purpose |
|---|---|
| **`prompts/unified_prompt.txt`** | **The main prompt.** Instructs Gemini to perform keyword extraction, skill matching, and resume generation in a single response. Uses `===ANALYSIS_START===` / `===RESUME_START===` markers for structured parsing. Enforces formatting rules, grouped skills, quantified bullets, and project ordering. |
| **`prompts/resume_generation_prompt.txt`** | Resume-only generation prompt. *(Legacy — kept for the API endpoint.)* |
| **`prompts/keyword_extraction_prompt.txt`** | Keyword extraction prompt. *(Legacy — kept for the API endpoint.)* |
| **`prompts/cover_letter_prompt.txt`** | Cover letter generation prompt. *(Future use.)* |

### Data

| File | Purpose |
|---|---|
| **`data/master_profile.json`** | Your complete professional profile in JSON format. Contains personal info, education, skills (grouped by category), experience (with bullet points and technologies), projects (with impact metrics and GitHub links), and certifications. **This is the single source of truth — the AI never invents data beyond what's here.** |
| **`data/resume_templates/ats_template.html`** | Jinja2 HTML template that wraps the generated markdown-to-HTML content. Defines the PDF styling: fonts, margins, heading hierarchy, and spacing. The `{{ content }}` variable is where the resume body gets injected. |

### Utilities

| File | Purpose |
|---|---|
| **`utils/pdf_exporter.py`** | Converts markdown → HTML (via `markdown` library) → renders it into the Jinja2 template → converts to PDF (via `pdfkit` + `wkhtmltopdf`). Auto-detects `wkhtmltopdf` at the default Windows install path. Falls back to saving `.md` if PDF generation fails. |
| **`utils/logger.py`** | Provides structured logging with timestamps and request IDs for tracing each resume generation through the pipeline. |

---

## 🔄 Pipeline Flow

```
┌─────────────────┐
│  Job Description │  (from .txt file)
│  (.txt file)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Profile Loader   │  Reads master_profile.json
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Profile          │  3k tokens → 800 tokens
│ Compressor       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Gemini API       │  ← 1 single call (unified_prompt.txt)
│ (2.5-flash)      │
│                  │  Returns: Analysis JSON + Resume Markdown
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Response Parser  │  Extracts analysis + resume from markers
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ ATS Optimizer    │  Fixes whitespace, strips fences, cleans bullets
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ PDF Exporter     │  Markdown → HTML (Jinja2) → PDF (wkhtmltopdf)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ outputs/resumes/ │  resume_xxxx.pdf + resume_xxxx_ats_report.txt
└─────────────────┘
```

---

## 📋 Requirements

- Python 3.10+
- Google Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))
- wkhtmltopdf ([Download](https://wkhtmltopdf.org/downloads.html)) — optional, falls back to `.md`

---

## 📜 License

MIT
