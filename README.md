
# ResumeIQ-AI
### 🚀 Live Demo

**Try ResumeIQ-AI here:**

[🌐 Launch ResumeIQ-AI Application](https://resumeiq-ai-atsresumescreening.streamlit.app/)

**GitHub Repository:** [ResumeIQ-AI](https://github.com/saravakotacharan/ResumeIQ-AI)

### AI-Powered Intelligent Resume Screening & Career Recommendation System

ResumeIQ-AI is an AI-powered resume screening and job recommendation platform built using Python, Streamlit, NLP, and Machine Learning.

It helps students analyze their resumes and enables HR professionals to screen multiple candidates, compare skills, and identify suitable candidates.

## Key Features

### Student Workspace
- Individual resume screening.
- Job role selection and skill matching.
- Custom job description analysis.
- Matched and missing skill identification.
- ATS scoring and semantic similarity.
- Personalized job recommendations.

### HR Workspace
- Multiple resume screening.
- Candidate comparison and ranking.
- Candidate suitability analysis.
- Interactive charts and visualizations.
- Individual and bulk CSV/PDF reports.

## Technology Stack

- Python
- Streamlit
- Pandas
- Matplotlib
- PyMuPDF
- FPDF2
- Sentence Transformers
- Scikit-learn

## Project Structure

```text
ResumeIQ-AI/
├── app.py
├── requirements.txt
├── config/
├── models/
├── services/
├── reports/
├── ui/
└── .streamlit/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/saravakotacharan/ResumeIQ-AI.git
cd ResumeIQ-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## How It Works

1. Upload a resume in PDF format.
2. Extract resume text and skills.
3. Select a job role or enter a job description.
4. Compare resume skills with job requirements.
5. Calculate weighted ATS and semantic scores.
6. Generate recommendations and candidate rankings.
7. Download analysis reports.

## Disclaimer

ResumeIQ-AI provides automated resume analysis and candidate matching. Its scores are decision-support indicators and do not guarantee a candidate's actual proficiency.

## Author

**Sarava Kotacharan**

GitHub: https://github.com/saravakotacharan

---

**ResumeIQ-AI — Making Resume Screening Smarter with AI.**
