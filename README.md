# 🚀 AI Resume Analyzer

An AI-powered Resume Analyzer that evaluates resumes against job descriptions, calculates an ATS (Applicant Tracking System) score, identifies missing skills, and generates personalized improvement suggestions using NLP and Large Language Models.

## 🌐 Live Demo

**Live Application:**
https://ai-resume-analyzer-5jebyvbsg8vhvezudjmh5t.streamlit.app/

## 📂 GitHub Repository

https://github.com/amanjha1807/AI-resume-analyzer

---

# 📌 Features

### Resume Parsing

* Upload resumes in PDF format
* Extract resume text automatically
* Detect education level
* Estimate years of experience

### ATS Score Calculation

* Skill matching between Resume and Job Description
* Keyword similarity using TF-IDF
* Experience evaluation
* Education matching
* Resume formatting analysis

### Skill Gap Analysis

* Identify matched skills
* Identify missing skills
* Show job-specific recommendations

### AI-Powered Feedback

* Personalized resume feedback using Groq LLM
* Resume improvement suggestions
* ATS optimization recommendations

### Interactive Dashboard

* User-friendly Streamlit interface
* Real-time ATS score generation
* Visual score breakdown

---

# 🛠️ Tech Stack

### Programming Language

* Python

### Frontend

* Streamlit

### NLP & AI

* spaCy
* Groq LLM

### Machine Learning

* Scikit-Learn
* TF-IDF Vectorization
* Cosine Similarity

### Data Processing

* Pandas
* NumPy

### Document Processing

* PyPDF

### Version Control & Deployment

* Git
* GitHub
* Streamlit Cloud

---

# 🏗️ Project Architecture

```text
User Uploads Resume
          │
          ▼
     PDF Parser
          │
          ▼
   Text Extraction
          │
          ▼
   Skill Extraction
          │
          ▼
 ATS Score Calculation
          │
          ▼
  Groq AI Feedback
          │
          ▼
  Final Analysis Report
```

---

# 📁 Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── extractor.py
├── parser.py
├── scorer.py
├── llm_insights.py
├── skills_db.py
├── requirements.txt
├── runtime.txt
├── README.md
│
└── .streamlit/
```

---

# ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/amanjha1807/AI-resume-analyzer.git
cd AI-resume-analyzer
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

### Run Application

```bash
streamlit run app.py
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

For Streamlit Cloud deployment, add the key inside Streamlit Secrets.

---

# 📈 Future Improvements

* Resume Ranking System
* Multiple Job Description Matching
* Interview Question Generation
* Career Roadmap Generator
* Semantic Search using Embeddings
* RAG-Based Career Assistant
* User Authentication
* Database Integration

---

# 🎯 Learning Outcomes

This project helped me gain hands-on experience with:

* NLP using spaCy
* ATS Scoring Logic
* TF-IDF and Cosine Similarity
* LLM Integration using Groq
* Git & GitHub Workflow
* Virtual Environments
* Debugging Dependency Issues
* Streamlit Deployment
* End-to-End AI Application Development

---

# 👨‍💻 Author

**Aman Jha**

B.Tech Information Technology
MITS Gwalior

GitHub: https://github.com/amanjha1807

---

⭐ If you found this project useful, consider giving it a star.
