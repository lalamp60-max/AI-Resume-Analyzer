# 🤖 AI Resume Analyzer

An AI-powered Resume Analyzer built using **Python, Machine Learning, and Streamlit** that helps job seekers evaluate their resumes, identify skill gaps, match resumes with job descriptions, and receive personalized recommendations to improve their resumes.

## 📌 Project Overview

AI Resume Analyzer is a web-based application designed to help students and job seekers understand how well their resumes match specific job roles.

Users can upload their resumes in PDF or DOCX format, select a target job role, or provide a custom job description. The system analyzes the resume, extracts relevant skills, calculates job matching scores, evaluates resume quality, and provides suggestions for improvement.

## 🎯 Objectives

- Automate resume analysis using Python.
- Extract relevant technical skills from resumes.
- Evaluate resume compatibility with selected job roles.
- Identify missing skills and skill gaps.
- Calculate resume matching and quality scores.
- Provide personalized resume improvement suggestions.
- Maintain analysis history and compare previous resume versions.

## ✨ Features

### 1. Resume Upload
- Upload resumes in PDF and DOCX formats.
- Extract resume text automatically.

### 2. Skill Extraction
- Identify technical skills from uploaded resumes.
- Analyze skills based on the selected job role.

### 3. Job Role Matching
- Supports multiple job roles:
  - Python Developer
  - Java Developer
  - Web Developer
  - Full Stack Developer
  - Data Analyst
  - Data Scientist
  - Machine Learning Engineer
  - AI Engineer
  - Cloud Engineer
  - DevOps Engineer

### 4. Custom Job Description Matching
- Enter a custom job description.
- Compare resume content with job requirements.
- Identify matching skills and missing keywords.

### 5. Resume Scoring
- Calculate resume matching scores.
- Display visual score representations.
- Evaluate resume compatibility with job requirements.

### 6. Resume Quality Analysis
- Evaluate important resume sections.
- Check resume completeness.
- Identify areas that need improvement.

### 7. Resume Enhancement Suggestions
- Identify weak bullet points.
- Suggest stronger action verbs.
- Check professional summary and project descriptions.
- Provide formatting and content improvement suggestions.

### 8. Personalized Recommendations
- Recommend skills to improve.
- Identify skill gaps.
- Provide suggestions based on analysis results.

### 9. PDF Analysis Report
- Generate downloadable PDF reports.
- Include resume analysis results and recommendations.

### 10. Analysis History
- Store previous analysis records using SQLite.
- View previous resume analysis details.
- Delete individual history records.
- Clear analysis history.

### 11. Resume Version Comparison
- Compare two previous resume analyses.
- Compare matching scores and resume quality scores.
- Identify improvements and decreases.
- Visualize score differences.
- Download comparison reports as PDF.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Machine Learning | Resume and job description matching |
| Scikit-learn | TF-IDF and Cosine Similarity |
| spaCy | Natural Language Processing |
| PyPDF | PDF text extraction |
| docx2txt | DOCX text extraction |
| SQLite | Analysis history storage |
| Plotly | Interactive visualizations |
| Matplotlib | Charts and visualizations |
| ReportLab | PDF report generation |
| Pandas | Data processing |

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
│
├── requirements.txt
│
├── data/
│   └── skills_database.json
│
├── modules/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── job_matcher.py
│   ├── resume_scorer.py
│   ├── recommendations.py
│   ├── resume_quality.py
│   ├── resume_enhancer.py
│   └── history_manager.py
│
├── assets/
│
├── reports/
│
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/lalamp60-max/AI-Resume-Analyzer.git
```

### Step 2: Navigate to the Project Folder

```bash
cd AI-Resume-Analyzer
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```powershell
venv\Scripts\activate
```

### Step 5: Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your default browser.

## 🔍 How It Works

1. User opens the AI Resume Analyzer application.
2. User uploads a PDF or DOCX resume.
3. User selects a job role or enters a custom job description.
4. The system extracts text from the uploaded resume.
5. Relevant skills and keywords are identified.
6. Resume content is compared with job requirements.
7. Matching and quality scores are calculated.
8. Resume improvement suggestions and recommendations are generated.
9. The user can download a PDF analysis report.
10. Previous analyses can be viewed and compared through history.

## 📊 Key Highlights

- Supports PDF and DOCX resumes.
- Multiple predefined job roles.
- Custom job description analysis.
- Automated skill extraction.
- Resume matching and quality evaluation.
- Personalized improvement recommendations.
- Downloadable PDF reports.
- SQLite-based analysis history.
- Resume version comparison.

## 🚀 Future Enhancements

- Integration with Large Language Models (LLMs).
- Advanced semantic resume matching.
- AI-powered resume rewriting.
- LinkedIn profile analysis.
- Job recommendation system.
- Advanced interview preparation suggestions.

## 🎓 Project Purpose

This project was developed as a practical application of Python programming, Machine Learning, Natural Language Processing, and web application development.

It demonstrates how AI and Machine Learning techniques can be applied to simplify resume evaluation and help job seekers improve their career opportunities.

## 👩‍💻 Developer

**Developed as an AI and Machine Learning project.**

GitHub Repository:

https://github.com/lalamp60-max/AI-Resume-Analyzer

---

⭐ If you find this project useful, consider giving it a star!