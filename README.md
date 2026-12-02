# 🤖 AI Resume Analyzer

\<p align="center">

&#x20; \<img src="[https://img.shields.io/badge/Python-3.13-blue?logo=python](https://img.shields.io/badge/Python-3.13-blue?logo=python)" />
&#x20; \<img src="[https://img.shields.io/badge/Machine%20Learning-TF--IDF-green](https://img.shields.io/badge/Machine%20Learning-TF--IDF-green)" />
&#x20; \<img src="[https://img.shields.io/badge/NLP-spaCy-orange](https://img.shields.io/badge/NLP-spaCy-orange)" />
&#x20; \<img src="[https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit](https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Live-success](https://img.shields.io/badge/Status-Live-success)" />

\</p>

\<h2 align="center">
&#x20; AI Powered Resume Analysis and Job Matching System
\</h2>

\<p align="center">

&#x20; \<a href="[https://ai-resume-analyzer-atts6bouqr5qqvsemwoibj.streamlit.app/](https://ai-resume-analyzer-atts6bouqr5qqvsemwoibj.streamlit.app/)">     \<img src="[https://img.shields.io/badge/🚀\_LIVE_DEMO-Click_Here-brightgreen?style=for-the-badge](https://img.shields.io/badge/🚀_LIVE_DEMO-Click_Here-brightgreen?style=for-the-badge)" />   \</a>

&#x20; \<a href="[https://github.com/lalamp60-max/AI-Resume-Analyzer](https://github.com/lalamp60-max/AI-Resume-Analyzer)">     \<img src="[https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge\&logo=github)" />   \</a>

\</p>

An AI-powered web application that analyzes resumes, extracts technical skills, evaluates resume quality, and matches resumes with selected job roles or custom job descriptions.

The application is developed using Python, Machine Learning, Natural Language Processing (NLP), Pandas, NumPy, Scikit-learn, spaCy, and Streamlit.

## 📌 Project Overview

The AI Resume Analyzer helps students and job seekers evaluate their resumes and understand how well their skills and qualifications match specific job requirements.

Users can upload their resumes in PDF or DOCX format, select a target job role, or provide a custom job description.

The application analyzes resume content, extracts relevant technical skills, calculates job matching scores, evaluates resume quality, and provides personalized recommendations to improve resumes.

It also provides analysis history, resume version comparison, downloadable PDF reports, and visual analytics.

## 🎯 Objectives

- Automate resume analysis using Python and Machine Learning.
- Extract relevant technical skills from uploaded resumes.
- Analyze resume compatibility with different job roles.
- Compare resumes with custom job descriptions.
- Identify matching and missing skills.
- Evaluate resume quality and completeness.
- Provide personalized resume improvement suggestions.
- Maintain previous resume analysis records.
- Compare different versions of resumes.
- Generate downloadable PDF analysis reports.

## ✨ Features

### 1. Home Dashboard

- Interactive and user-friendly dashboard.
- Professional application interface.
- Easy navigation between application sections.
- Overview of resume analysis functionality.

### 2. Resume Upload and Parsing

- Upload resumes in PDF format.
- Upload resumes in DOCX format.
- Extract text automatically from uploaded resumes.
- Process extracted resume content for further analysis.

### 3. Job Role Selection

Supports analysis for multiple job roles:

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
- Identify matching skills and keywords.
- Analyze compatibility with the provided job description.

### 5. Skill Extraction

- Extract technical skills from resumes.
- Identify relevant skills based on the selected job role.
- Display matched and missing skills.
- Analyze technical skill coverage.

### 6. Resume Matching Score

- Calculate resume and job matching scores.
- Use TF-IDF and Cosine Similarity for text comparison.
- Display matching scores visually.
- Identify areas where the resume matches job requirements.

### 7. Resume Quality Analysis

- Evaluate resume completeness.
- Check important resume sections.
- Identify missing or incomplete sections.
- Display resume quality scores.
- Provide suggestions to improve resume quality.

### 8. Resume Enhancement Suggestions

- Analyze professional summary.
- Check project descriptions.
- Identify weak bullet points.
- Suggest stronger action verbs.
- Check achievements and content presentation.
- Provide resume formatting suggestions.

### 9. Personalized Recommendations

- Recommend skills to improve.
- Identify skill gaps.
- Provide job-role-based suggestions.
- Suggest improvements based on resume analysis.

### 10. Analysis History

- Store previous resume analysis records using SQLite.
- View previous analysis details.
- Display analysis history.
- Delete individual analysis records.
- Clear analysis history.
- Track previous resume matching and quality scores.

### 11. Resume Version Comparison

- Compare two previous resume analyses.
- Compare job matching scores.
- Compare resume quality scores.
- Identify score improvements and decreases.
- Display visual score comparisons.
- Generate downloadable comparison PDF reports.

### 12. Download Resume Analysis Report

- Generate individual resume analysis reports.
- Download analysis results in PDF format.
- Include matching scores and resume quality details.
- Include skill analysis and recommendations.

### 13. Download Comparison Report

- Generate PDF reports for resume version comparisons.
- Display previous and latest resume scores.
- Include score differences and improvement summaries.

## 🛠️ Technologies Used

| Technology        | Purpose                              |
| ----------------- | ------------------------------------ |
| Python            | Programming Language                 |
| Streamlit         | Web Application Framework            |
| Scikit-learn      | Machine Learning and Text Similarity |
| TF-IDF            | Text Feature Extraction              |
| Cosine Similarity | Resume and Job Description Matching  |
| spaCy             | Natural Language Processing          |
| Pandas            | Data Processing                      |
| NumPy             | Numerical Operations                 |
| PyPDF             | PDF Text Extraction                  |
| docx2txt          | DOCX Text Extraction                 |
| SQLite            | Analysis History Storage             |
| Plotly            | Interactive Visualizations           |
| Matplotlib        | Data Visualization                   |
| ReportLab         | PDF Report Generation                |
| JSON              | Skills Database Storage              |

## 🤖 Machine Learning and NLP Techniques

### TF-IDF (Term Frequency-Inverse Document Frequency)

TF-IDF is used to convert resume and job description text into numerical feature representations.

It helps identify important words and keywords in the documents.

### Cosine Similarity

Cosine Similarity is used to measure the similarity between resume content and job description content.

It helps calculate how closely the uploaded resume matches the selected job requirements.

### Natural Language Processing

spaCy is used as part of the NLP processing pipeline to support text analysis.

### Resume Analysis Factors

The system analyzes:

- Technical Skills
- Job-related Keywords
- Resume Content
- Professional Summary
- Project Descriptions
- Resume Completeness
- Job Description Compatibility

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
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
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/lalamp60-max/AI-Resume-Analyzer.git
```

### Step 2: Open Project Folder

```bash
cd AI-Resume-Analyzer
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

Windows:

```powershell
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser:

```text
http://localhost:8501
```

## 🔍 How It Works

1. User opens the AI Resume Analyzer application.
2. User uploads a resume in PDF or DOCX format.
3. User selects a target job role or enters a custom job description.
4. The system extracts text from the uploaded resume.
5. Relevant technical skills and keywords are identified.
6. Resume content is compared with job requirements.
7. Matching scores are calculated using TF-IDF and Cosine Similarity.
8. Resume quality is evaluated.
9. The application identifies missing skills and improvement areas.
10. Personalized recommendations are displayed.
11. Users can download detailed PDF analysis reports.
12. Previous analyses can be viewed and compared through Analysis History.

## 📊 Analysis Results

The application provides:

- Resume Matching Score
- Resume Quality Score
- Matched Skills
- Missing Skills
- Job-related Keyword Analysis
- Resume Completeness Analysis
- Resume Enhancement Suggestions
- Personalized Recommendations
- Resume Version Comparison

## 📈 Key Highlights

- Supports PDF and DOCX resume formats.
- Multiple predefined job roles.
- Custom job description analysis.
- Automated technical skill extraction.
- Machine Learning-based text similarity.
- Resume quality evaluation.
- Personalized improvement suggestions.
- Interactive dashboard and visualizations.
- Downloadable PDF reports.
- SQLite-based analysis history.
- Resume version comparison.
- Live web application deployment.

## 🔮 Future Enhancements

- Integration with Large Language Models (LLMs).
- Advanced semantic resume matching.
- AI-powered resume rewriting.
- LinkedIn profile analysis.
- Job recommendation system.
- Advanced candidate evaluation.
- Interview preparation recommendations.
- Integration with online job portals.

---

## 🌐 Live Demo

Try the application here:

[https://ai-resume-analyzer-atts6bouqr5qqvsemwoibj.streamlit.app/](https://ai-resume-analyzer-atts6bouqr5qqvsemwoibj.streamlit.app/)

## 💻 GitHub Repository

[https://github.com/lalamp60-max/AI-Resume-Analyzer](https://github.com/lalamp60-max/AI-Resume-Analyzer)

---

## 👩‍💻 Developed By

**Padmini Lalam**

Information Technology Student

## 📜 License

This project is developed for educational and academic purposes.
