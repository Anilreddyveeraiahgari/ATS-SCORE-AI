
# ATS-SCORE-AI

### AI-Powered Resume Analyzer & Job Description Matching System

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Supabase](https://img.shields.io/badge/Supabase-Database-3ECF8E?logo=supabase)
![License](https://img.shields.io/badge/License-MIT-green)
![Deployment](https://img.shields.io/badge/Deployment-Streamlit_Cloud-brightgreen)

## Live Application

**[Launch ATS-SCORE-AI](https://ats-score-ai.streamlit.app/)**

## Project Overview

ATS-SCORE-AI is an AI-powered resume analysis application designed to help job seekers evaluate and improve their resumes for Applicant Tracking Systems (ATS).

The application combines Natural Language Processing (NLP), machine learning, generative AI, semantic similarity and rule-based scoring to analyze resume quality, identify missing keywords, validate technical skills and provide actionable feedback.

It supports general resume evaluation and job description comparison through an interactive web interface.

## Key Features

- AI-powered resume analysis
- Overall ATS score and component breakdown
- Resume and job description comparison
- Semantic similarity analysis
- Keyword extraction and fuzzy matching
- Missing keyword identification
- Technical skill validation
- Detailed feedback and improvement suggestions
- PDF and DOCX resume parsing
- Google authentication
- Email and password authentication
- User-specific analysis history
- PDF report export functionality


## Machine Learning Research & Fine-Tuning

In addition to the deployed ATS application, this project includes a domain-specific sentence embedding experiment for resume and job description matching.

### Experimental Model

- Base model: all-mpnet-base-v2
- Architecture: MPNet
- Embedding dimensions: 768
- Dataset: 280 resume and job description pairs
- Training epochs: 10
- Batch size: 16

### Model Performance

| Evaluation Metric | Result |
|---|---:|
| Base Model MAE | 0.1946 |
| Fine-Tuned Model MAE | 0.0985 |
| Reported MAE Reduction | 49.37% |
| Validation Pearson Correlation | 0.7731 |
| Validation Spearman Correlation | 0.7676 |

The experimental fine-tuning reduced the recorded mean absolute error. Further evaluation on a larger independent dataset is needed to establish generalization.

### Experimental Resources

- [ML Experiment Documentation](ml_experiments/README.md)
- [Semantic Embedding Notebook](ml_experiments/notebooks/02_BERT_EMBEDDINGS.ipynb)

The fine-tuned MPNet model is maintained as a separate research component. The live application uses all-MiniLM-L6-v2 and Groq for its production analysis pipeline.


## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit, CSS |
| Backend | FastAPI, Uvicorn, Pydantic |
| Artificial Intelligence | Groq, GPT-OSS-120B |
| Natural Language Processing | spaCy |
| Machine Learning | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Semantic Similarity | NumPy, Cosine Similarity |
| Keyword Matching | RapidFuzz |
| Document Parsing | pdfplumber, PyPDF2, python-docx |
| Database | Supabase, PostgreSQL |
| Authentication | Supabase Auth, Google OIDC |
| Report Generation | Jinja2, WeasyPrint |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[Authentication]
    C --> D[Google OIDC]
    C --> E[Supabase Auth]
    B --> F[Integrated FastAPI Backend]
    F --> G[Resume Parser]
    G --> H[Groq AI Extraction]
    H --> I[NLP and ML Analysis]
    I --> J[ATS Scoring Engine]
    I --> K[Job Description Matching]
    J --> L[Feedback and Recommendations]
    K --> L
    L --> M[Results Dashboard]
    L --> N[Supabase Database]
    L --> O[PDF Report Generation]
```

## Application Workflow

1. Authenticate using Google or email and password.
2. Upload a resume in PDF or DOCX format.
3. Select general ATS analysis or job description comparison.
4. Extract and validate resume information.
5. Perform AI-powered structured information extraction.
6. Apply NLP, semantic similarity and keyword matching.
7. Calculate the overall ATS score.
8. Generate detailed feedback and improvement suggestions.
9. Display the analysis through an interactive dashboard.

## ATS Scoring Components

| Component | Maximum Points |
|---|---:|
| Formatting | 20 |
| Keywords and Skills | 25 |
| Content Quality | 25 |
| Skill Validation | 15 |
| ATS Compatibility | 15 |
| Total Component Points | 100 |

The overall score is calculated using normalized weighted component scores, with additional bonuses and penalties.

### Job Description Matching

The job description match percentage combines:

- Keyword overlap: 60%
- Semantic similarity: 40%

Semantic similarity is calculated using sentence embeddings and cosine similarity.

The ATS score is a custom evaluation heuristic and does not guarantee acceptance by an employer's ATS.

## Project Structure

```text
ATS-SCORE-AI/
│
├── backend/
│   ├── api/
│   │   ├── auth.py
│   │   └── routes.py
│   ├── core/
│   │   └── config.py
│   ├── database/
│   │   └── supabase_db.py
│   ├── models/
│   │   └── schemas.py
│   ├── services/
│   │   ├── ats_scorer.py
│   │   ├── groq_parser.py
│   │   ├── resume_parser.py
│   │   ├── resume_analyzer.py
│   │   ├── jd_matcher.py
│   │   ├── feedback_engine.py
│   │   ├── completions.py
│   │   ├── recommendation_engine.py
│   │   ├── report_generator.py
│   │   └── pdf_export.py
│   ├── utils/
│   │   ├── file_utils.py
│   │   └── matching.py
│   └── main.py
│
├── frontend/
│   ├── .streamlit/
│   ├── assets/
│   ├── components/
│   ├── services/
│   ├── views/
│   └── streamlit_app.py
│
├── .gitignore
├── LICENSE
├── README.md
├── packages.txt
└── requirements.txt
```

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anilreddyveeraiahgari/ATS-SCORE-AI.git
cd ATS-SCORE-AI
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

For macOS, install the required system libraries:

```bash
brew install libmagic pango cairo
```

### 4. Configure environment variables

Create a private `.env` file in the project root.

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_public_key
SUPABASE_KEY=your_server_only_key
SUPABASE_JWT_SECRET=your_legacy_jwt_secret_if_required
GROQ_API_KEY=your_groq_api_key
```

Configure Google authentication separately using Streamlit secrets and the appropriate Google OAuth client credentials.

Never commit actual credentials to GitHub.

### 5. Run the application

```bash
streamlit run frontend/streamlit_app.py
```

Open `http://localhost:8501` in your browser.

### Optional: Run the standalone FastAPI backend

```bash
uvicorn backend.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Cloud Deployment

The application is deployed using Streamlit Community Cloud.

| Configuration | Value |
|---|---|
| Repository | ATS-SCORE-AI |
| Branch | main |
| Entry Point | frontend/streamlit_app.py |
| Python Dependencies | requirements.txt |
| System Dependencies | packages.txt |
| Database | Supabase PostgreSQL |

The cloud architecture integrates the backend directly within the Streamlit application process, eliminating the need for a separately hosted FastAPI server.

## Security and Privacy

- Credentials are managed through environment variables and Streamlit secrets.
- Authentication uses Google OIDC and Supabase Auth.
- Analysis history operations are scoped to verified user identities.
- Resume and job description text may be processed by the external Groq API.
- Analysis results may be stored in Supabase.

Users should avoid uploading unnecessary sensitive personal information.

## Future Enhancements

- OCR support for scanned resumes
- Advanced resume quality evaluation
- AI-powered resume rewriting
- Personalized career recommendations
- Enhanced report generation
- Automated testing and CI/CD
- Improved scoring accuracy and performance

## Project Status

The application is deployed, and Google sign-in and general resume analysis have been demonstrated successfully.

Additional testing is required for full history persistence, job description matching, account isolation and PDF report export.

## Author

**Anilreddy Veeraiahgari**

AI & Machine Learning | Generative AI | Software Development

- [GitHub Profile](https://github.com/Anilreddyveeraiahgari)
- [Live Application](https://ats-score-ai.streamlit.app/)

## License

This repository includes the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgments

Built using open-source technologies, pretrained NLP models, AI inference services and managed cloud infrastructure.

