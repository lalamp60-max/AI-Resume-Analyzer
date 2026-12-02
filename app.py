import streamlit as st
import plotly.graph_objects as go
import pandas as pd

from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.barcharts import VerticalBarChart
from modules.resume_parser import extract_resume_text
from modules.job_matcher import analyze_job_match
from modules.resume_scorer import calculate_resume_score
from modules.resume_quality import analyze_resume_quality

from modules.recommendations import (
    generate_recommendations,
    get_recommendation_summary
)

from modules.resume_enhancer import analyze_resume_enhancement

from modules.history_manager import (
    initialize_database,
    save_analysis,
    get_all_history,
    get_analysis_by_id,
    delete_analysis,
    clear_all_history
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# INITIALIZE HISTORY DATABASE
# ==================================================

initialize_database()


# ==================================================
# SESSION STATE
# ==================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "resume_text" not in st.session_state:
    st.session_state.resume_text = None

if "resume_name" not in st.session_state:
    st.session_state.resume_name = None

if "upload_version" not in st.session_state:
    st.session_state.upload_version = 0


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #080d24 0%,
        #101a3d 50%,
        #17143d 100%
    );
    color: #ffffff;
}

header {
    visibility: visible !important;
    background: transparent !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
    visibility: visible !important;
}

[data-testid="stToolbar"] {
    visibility: visible !important;
}

footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111a3b,
        #17143d
    ) !important;

    border-right: 1px solid rgba(255,255,255,0.1);
    min-width: 250px;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"] {
    visibility: visible !important;
    display: flex !important;
    opacity: 1 !important;
}

.main-title {
    font-size: 48px;
    font-weight: 800;
    text-align: center;

    background: linear-gradient(
        90deg,
        #60a5fa,
        #a78bfa,
        #ec4899
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    margin-bottom: 10px;
}

.subtitle {
    color: #bdc8e8;
    font-size: 18px;
    text-align: center;
}

.custom-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 18px;
    padding: 25px;
    margin-bottom: 18px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

.feature-card {
    background: linear-gradient(
        145deg,
        rgba(59,130,246,0.18),
        rgba(139,92,246,0.13)
    );

    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 16px;
    padding: 22px;
    min-height: 170px;
    margin-bottom: 15px;
}

.feature-icon {
    font-size: 35px;
}

.feature-title {
    font-size: 19px;
    font-weight: 700;
    color: #ffffff;
    margin-top: 10px;
}

.feature-description {
    color: #c5cee5;
    font-size: 14px;
}

.metric-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 16px;
    padding: 22px;
    text-align: center;
}

.metric-number {
    font-size: 32px;
    font-weight: 800;
    color: #93c5fd;
}

.metric-label {
    color: #cbd5e1;
    font-size: 14px;
}

.section-title {
    font-size: 25px;
    font-weight: 750;
    color: #ffffff;
    margin-top: 25px;
    margin-bottom: 15px;
}

.stButton > button {
    border-radius: 10px;
    border: none;

    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );

    color: white;
    font-weight: 700;
    padding: 10px 25px;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #7c3aed,
        #db2777
    );

    transform: translateY(-2px);
}

.stTextArea textarea,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #182448;
    color: white;
    border-radius: 10px;
}

[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.05);
    border: 1px dashed #647de0;
    border-radius: 15px;
    padding: 15px;
}

.recommendation-card {
    background: rgba(255,255,255,0.07);
    border-left: 5px solid #8b5cf6;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 14px;
}

.quality-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 14px;
    padding: 17px;
    margin-bottom: 12px;
}

.enhancement-card {
    background: linear-gradient(
        145deg,
        rgba(59,130,246,0.15),
        rgba(139,92,246,0.12)
    );

    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 15px;
}

.footer {
    text-align: center;
    color: #8996bd;
    padding: 30px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# REUSABLE PDF HELPERS
# ==================================================

def add_pdf_heading(elements, title, heading_style):

    elements.append(
        Paragraph(
            escape(title),
            heading_style
        )
    )


def add_pdf_bullet(elements, text, normal_style):

    elements.append(
        Paragraph(
            "&#8226; " + escape(str(text)),
            normal_style
        )
    )

    elements.append(Spacer(1, 5))


# ==================================================
# PDF REPORT
# ==================================================

def create_pdf_report(
    result,
    score_result,
    recommendations,
    quality_result,
    enhancement_result
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=23,
        textColor=colors.HexColor("#1D4ED8"),
        alignment=TA_CENTER,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#1D4ED8"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    elements = []

    elements.append(
        Paragraph("AI RESUME ANALYZER", title_style)
    )

    elements.append(
        Paragraph(
            "Complete Resume Analysis and Enhancement Report",
            ParagraphStyle(
                "Subtitle",
                parent=normal_style,
                alignment=TA_CENTER
            )
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Generated On: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            f"Job Role: {escape(str(result.get('job_role', 'Custom Job Description')))}",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            f"Resume File: {escape(str(st.session_state.resume_name or 'Uploaded Resume'))}",
            normal_style
        )
    )

    elements.append(Spacer(1, 15))

    # 1. JOB MATCH ANALYSIS

    add_pdf_heading(
        elements,
        "1. Job Match Analysis",
        heading_style
    )

    score_data = [
        ["Metric", "Score"],
        ["Estimated Match Score", f"{score_result['final_score']}%"],
        ["Skill Match", f"{result['skill_match_percentage']}%"],
        ["Text Similarity", f"{result['text_similarity_percentage']}%"],
        ["Keyword Match", f"{result['keyword_match_percentage']}%"],
        ["Category", score_result["category"]]
    ]

    score_table = Table(
        score_data,
        colWidths=[260, 200]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#EFF6FF"))
    ]))

    elements.append(score_table)

    # 2. RESUME QUALITY ANALYSIS

    add_pdf_heading(
        elements,
        "2. Resume Quality Analysis",
        heading_style
    )

    quality_data = [
        ["Metric", "Result"],
        ["Completeness", f"{quality_result['completeness_percentage']}%"],
        [
            "Sections Found",
            f"{quality_result['found_sections']} / {quality_result['total_sections']}"
        ],
        ["Quality Category", quality_result["category"]]
    ]

    quality_table = Table(
        quality_data,
        colWidths=[260, 200]
    )

    quality_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#7C3AED")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F3E8FF"))
    ]))

    elements.append(quality_table)

    add_pdf_heading(
        elements,
        "Resume Section Status",
        heading_style
    )

    section_data = [["Resume Section", "Status"]]

    for section, details in quality_result["sections"].items():

        section_data.append([
            section,
            details["status"]
        ])

    section_table = Table(
        section_data,
        colWidths=[260, 200]
    )

    section_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    elements.append(section_table)

    add_pdf_heading(
        elements,
        "Resume Quality Recommendations",
        heading_style
    )

    for recommendation in quality_result["recommendations"]:

        add_pdf_bullet(
            elements,
            recommendation,
            normal_style
        )

    # 3. TECHNICAL SKILLS

    add_pdf_heading(
        elements,
        "3. Technical Skills Analysis",
        heading_style
    )

    matched = result.get("matched_skills", [])
    missing = result.get("missing_skills", [])
    skills = result.get("resume_skills", [])

    elements.append(
        Paragraph(
            "<b>Matched Skills:</b> " +
            (escape(", ".join(matched)) if matched else "None"),
            normal_style
        )
    )

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(
            "<b>Missing Skills:</b> " +
            (escape(", ".join(missing)) if missing else "None"),
            normal_style
        )
    )

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(
            "<b>Extracted Skills:</b> " +
            (escape(", ".join(skills)) if skills else "None"),
            normal_style
        )
    )

    # 4. PERSONALIZED RECOMMENDATIONS

    add_pdf_heading(
        elements,
        "4. Personalized Job Recommendations",
        heading_style
    )

    for rec in recommendations:

        elements.append(
            Paragraph(
                f"<b>{escape(str(rec['title']))}</b> "
                f"({escape(str(rec['priority']))} Priority)",
                normal_style
            )
        )

        elements.append(
            Paragraph(
                escape(str(rec["suggestion"])),
                normal_style
            )
        )

        elements.append(Spacer(1, 8))

    # 5. RESUME ENHANCEMENT ANALYSIS

    add_pdf_heading(
        elements,
        "5. AI-Powered Resume Enhancement Suggestions",
        heading_style
    )

    summary = enhancement_result["summary_analysis"]

    elements.append(
        Paragraph(
            f"<b>Professional Summary Status:</b> "
            f"{escape(summary['status'])}",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            escape(summary["message"]),
            normal_style
        )
    )

    for suggestion in summary["suggestions"]:

        add_pdf_bullet(elements, suggestion, normal_style)

    project = enhancement_result["project_analysis"]

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(
            f"<b>Project Section Status:</b> "
            f"{escape(project['status'])}",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            escape(project["message"]),
            normal_style
        )
    )

    for suggestion in project["suggestions"]:

        add_pdf_bullet(elements, suggestion, normal_style)

    add_pdf_heading(
        elements,
        "Weak Bullet Point Detection",
        heading_style
    )

    weak_points = enhancement_result["weak_bullet_points"]

    if weak_points:

        for point in weak_points:

            add_pdf_bullet(elements, point, normal_style)

    else:

        elements.append(
            Paragraph(
                "No common weak phrases were detected.",
                normal_style
            )
        )

    action_verbs = enhancement_result["action_verbs"]

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(
            "<b>Action Verbs Found:</b> " +
            (
                escape(", ".join(action_verbs["found_verbs"]))
                if action_verbs["found_verbs"] else "None detected"
            ),
            normal_style
        )
    )

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(
            "<b>Suggested Action Verbs:</b> " +
            escape(", ".join(action_verbs["suggested_verbs"])),
            normal_style
        )
    )

    achievement = enhancement_result["achievement_analysis"]

    add_pdf_heading(
        elements,
        "Achievement Analysis",
        heading_style
    )

    elements.append(
        Paragraph(
            f"Detected measurable details: "
            f"{achievement['achievement_count']}",
            normal_style
        )
    )

    for suggestion in achievement["suggestions"]:

        add_pdf_bullet(elements, suggestion, normal_style)

    formatting = enhancement_result["formatting_analysis"]

    add_pdf_heading(
        elements,
        "Resume Formatting Recommendations",
        heading_style
    )

    elements.append(
        Paragraph(
            f"Non-empty lines: {formatting['total_lines']}",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            f"Long lines detected: {formatting['long_lines_count']}",
            normal_style
        )
    )

    for suggestion in formatting["suggestions"]:

        add_pdf_bullet(elements, suggestion, normal_style)

    # DISCLAIMER

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Disclaimer: This report provides estimated resume-to-job "
            "matching, section completeness checks and rule-based "
            "enhancement suggestions. It is not an official ATS score "
            "or a guarantee of recruitment. Recommendations should be "
            "reviewed and adapted to reflect genuine skills, experience "
            "and achievements.",
            styles["Italic"]
        )
    )

    doc.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

def render_sidebar():

    with st.sidebar:

        st.markdown("""
        <div style="text-align:center;padding:15px;">
            <div style="font-size:45px;">📄</div>
            <h2 style="color:#93c5fd;">AI Resume Analyzer</h2>
            <p style="color:#a5b4fc;">Smart Career Assistant</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        if st.button("🏠 Home", use_container_width=True):

            st.session_state.page = "home"
            st.rerun()

        if st.button("📊 Dashboard", use_container_width=True):

            st.session_state.page = "dashboard"
            st.rerun()

        if st.button("📚 Analysis History", use_container_width=True):

            st.session_state.page = "history"
            st.rerun()

        st.markdown("---")

        st.markdown("### 📌 Features")

        st.markdown("""
        - Resume Upload
        - Skill Extraction
        - Job Role Matching
        - Resume Scoring
        - Resume Quality Analysis
        - Resume Enhancement Analysis
        - Smart Recommendations
        - PDF Report
        - Analysis History
        """)

        st.markdown("---")

        st.caption("Built with Python + Streamlit")


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

def home_page():

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        "<div style='text-align:center;font-size:75px;'>📄🤖</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        '<h1 class="main-title">AI RESUME ANALYZER</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">'
        'Smart Resume Analysis | Skill Matching | Career Recommendations'
        '</p>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
<div class="custom-card" style="text-align:center;padding:40px;">
<h2 style="color:#ffffff;font-size:30px;">Build a Stronger Resume.</h2>
<h2 style="color:#93c5fd;font-size:28px;">Discover Better Career Opportunities.</h2>
<p style="color:#cbd5e1;font-size:17px;line-height:1.8;">
Analyze your resume using intelligent text processing. Identify your
technical strengths, discover missing skills, compare your profile
with job requirements and receive personalized recommendations
to improve your resume.
</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    features = [
        ("📊", "Resume Analysis", "Extract and analyze resume information."),
        ("🎯", "Job Matching", "Compare your skills with job requirements."),
        ("🚀", "Smart Recommendations", "Get suggestions to improve your profile.")
    ]

    for col, feature in zip([col1, col2, col3], features):

        with col:

            st.markdown(f"""
            <div class="feature-card" style="text-align:center;">
                <div class="feature-icon">{feature[0]}</div>
                <div class="feature-title">{feature[1]}</div>
                <p class="feature-description">{feature[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        if st.button(
            "🚀 START ANALYZING YOUR RESUME",
            use_container_width=True
        ):

            st.session_state.page = "dashboard"
            st.rerun()

    st.markdown("""
    <div class="footer">
        AI Resume Analyzer | Powered by Python, Streamlit and Machine Learning
        <br>
        © 2026 AI Resume Analyzer. All Rights Reserved.
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# DASHBOARD PAGE
# ==================================================

def dashboard_page():

    render_sidebar()

    st.markdown(
        '<h1 class="main-title">Resume Analysis Dashboard</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">'
        'Upload your resume and discover how well it matches your target job.'
        '</p>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # RESUME UPLOAD

    st.markdown(
        '<div class="section-title">📁 Upload Your Resume</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Choose your resume (PDF or DOCX)",
        type=["pdf", "docx"],
        help="Upload a PDF or Word document.",
        key=f"resume_uploader_{st.session_state.upload_version}"
    )

    if uploaded_file:

        st.success(
            f"Uploaded Successfully: {uploaded_file.name}"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # JOB ROLE

    st.markdown(
        '<div class="section-title">🎯 Select Your Target Job</div>',
        unsafe_allow_html=True
    )

    job_roles = [
        "Python Developer",
        "Java Developer",
        "Web Developer",
        "Full Stack Developer",
        "Data Analyst",
        "Data Scientist",
        "Machine Learning Engineer",
        "AI Engineer",
        "Cloud Engineer",
        "DevOps Engineer"
    ]

    selected_role = st.selectbox(
        "Choose Job Role",
        job_roles
    )

    st.markdown("### 📝 Or Paste a Custom Job Description")

    job_description = st.text_area(
        "Job Description",
        placeholder=(
            "Paste the job description here...\n\n"
            "Example: We are looking for a Python Developer "
            "with Python, SQL, Django and REST API skills."
        ),
        height=160
    )

    st.info(
        "If you paste a custom job description, the analyzer compares "
        "your resume against the technical skills mentioned in that JD. "
        "If you leave it empty, the analyzer uses the complete selected "
        "job role skills database."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ANALYZE BUTTON

    if st.button(
        "🔍 ANALYZE MY RESUME",
        use_container_width=True
    ):

        if uploaded_file is None:

            st.error("Please upload your resume first.")

        else:

            try:

                with st.spinner(
                    "Analyzing your resume... Please wait."
                ):

                    # EXTRACT RESUME TEXT

                    resume_text = extract_resume_text(uploaded_file)

                    # PREPARE JOB DESCRIPTION

                    if not job_description.strip():

                        from modules.job_matcher import (
                            get_role_required_skills
                        )

                        from modules.skill_extractor import (
                            load_skills_database
                        )

                        database = load_skills_database()

                        required_skills = get_role_required_skills(
                            selected_role,
                            database
                        )

                        analysis_description = (
                            f"Job Role: {selected_role}. "
                            f"Required skills: "
                            f"{', '.join(required_skills)}."
                        )

                    else:

                        analysis_description = job_description

                    # JOB MATCHING

                    match_result = analyze_job_match(
                        resume_text,
                        analysis_description,
                        selected_role,
                        use_role_skills=not bool(job_description.strip())
                    )

                    # RESUME SCORE

                    score_result = calculate_resume_score(
                        match_result
                    )

                    # RESUME QUALITY

                    quality_result = analyze_resume_quality(
                        resume_text
                    )

                    # JOB RECOMMENDATIONS

                    recommendations = generate_recommendations(
                        match_result,
                        score_result
                    )

                    recommendation_summary = get_recommendation_summary(
                        recommendations
                    )

                    # RESUME ENHANCEMENT

                    enhancement_result = analyze_resume_enhancement(
                        resume_text
                    )

                    # SAVE SESSION RESULTS

                    st.session_state.resume_text = resume_text
                    st.session_state.resume_name = uploaded_file.name

                    st.session_state.analysis_result = {
                        "match": match_result,
                        "score": score_result,
                        "quality": quality_result,
                        "recommendations": recommendations,
                        "summary": recommendation_summary,
                        "enhancement": enhancement_result,
                        "job_role": selected_role
                    }

                    # SAVE ANALYSIS TO DATABASE

                    try:

                        save_analysis(
                            resume_name=uploaded_file.name,
                            job_role=selected_role,
                            match_score=score_result["final_score"],
                            quality_score=quality_result["completeness_percentage"]
                        )

                        history_saved = True

                    except Exception as history_error:

                        history_saved = False

                        st.warning(
                            f"Analysis completed, but history could not be saved: "
                            f"{history_error}"
                        )

                st.success(
                    "Resume Analysis Completed Successfully!"
                )

                if history_saved:

                    st.success(
                        "📚 Analysis has also been saved to your History."
                    )

            except Exception as error:

                st.error(f"Analysis Error: {error}")

    # ==================================================
    # DISPLAY ANALYSIS RESULTS
    # ==================================================

    if st.session_state.analysis_result:

        result_data = st.session_state.analysis_result

        match = result_data["match"]
        score = result_data["score"]
        quality = result_data["quality"]
        recommendations = result_data["recommendations"]
        summary = result_data["summary"]
        enhancement = result_data["enhancement"]

        st.markdown("---")

        st.markdown(
            '<h2 class="section-title">📊 Resume Analysis Results</h2>',
            unsafe_allow_html=True
        )

        # JOB MATCH SCORE METRICS

        c1, c2, c3, c4 = st.columns(4)

        metrics = [
            (c1, score["final_score"], "Estimated Match Score"),
            (c2, match["skill_match_percentage"], "Skill Match"),
            (c3, match["text_similarity_percentage"], "Text Similarity"),
            (c4, match["keyword_match_percentage"], "Keyword Match")
        ]

        for col, value, label in metrics:

            with col:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-number">{value}%</div>
                    <div class="metric-label">{label}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="custom-card" style="text-align:center;">
                <h2 style="color:#93c5fd;">
                    {escape(str(score['category']))}
                </h2>
                <p style="color:#cbd5e1;">
                    {escape(str(score['message']))}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # JOB MATCH GAUGE

        st.markdown("### 🎯 Overall Match Score")

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=score["final_score"],
                number={"suffix": "%"},
                title={"text": "Estimated Resume Match"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "#8b5cf6"},
                    "bgcolor": "#1e293b",
                    "steps": [
                        {"range": [0, 40], "color": "#7f1d1d"},
                        {"range": [40, 70], "color": "#854d0e"},
                        {"range": [70, 100], "color": "#14532d"}
                    ]
                }
            )
        )

        gauge.update_layout(
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            gauge,
            use_container_width=True
        )

        # RESUME QUALITY ANALYSIS

        st.markdown("---")
        st.markdown("## 📋 Resume Quality Analysis")

        st.markdown(
            """
            <p style="color:#bdc8e8;">
            Check the completeness of important sections in your resume.
            </p>
            """,
            unsafe_allow_html=True
        )

        q1, q2, q3 = st.columns(3)

        with q1:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">
                    {quality['completeness_percentage']}%
                </div>
                <div class="metric-label">Resume Completeness</div>
            </div>
            """, unsafe_allow_html=True)

        with q2:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">
                    {quality['found_sections']}/{quality['total_sections']}
                </div>
                <div class="metric-label">Sections Found</div>
            </div>
            """, unsafe_allow_html=True)

        with q3:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number" style="font-size:25px;">
                    {escape(str(quality['category']))}
                </div>
                <div class="metric-label">Resume Quality Category</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("### 📈 Resume Completeness")

        st.progress(
            quality["completeness_percentage"] / 100
        )

        st.markdown("### 📝 Resume Section Checklist")

        section_items = list(quality["sections"].items())

        left_sections = section_items[:4]
        right_sections = section_items[4:]

        col1, col2 = st.columns(2)

        with col1:

            for section, details in left_sections:

                if details["status"] == "Found":
                    st.success(f"✅ {section}")
                else:
                    st.error(f"❌ {section}")

        with col2:

            for section, details in right_sections:

                if details["status"] == "Found":
                    st.success(f"✅ {section}")
                else:
                    st.error(f"❌ {section}")

        st.markdown("### ⚠️ Missing Resume Sections")

        if quality["missing_sections"]:

            for section in quality["missing_sections"]:
                st.warning(f"Consider adding: {section}")

        else:

            st.success(
                "All checked resume sections were detected!"
            )

        st.markdown("### 💡 Resume Quality Suggestions")

        for recommendation in quality["recommendations"]:
            st.info(recommendation)

        st.caption(
            "Note: This is a basic section-presence check based on "
            "text patterns. It does not evaluate the actual quality "
            "or accuracy of section content. Missing experience or "
            "certifications may be normal for freshers."
        )

        # TECHNICAL SKILLS ANALYSIS

        st.markdown("---")
        st.markdown("## 💻 Technical Skills Analysis")

        col1, col2 = st.columns(2)

        matched = match.get("matched_skills", [])
        missing = match.get("missing_skills", [])

        with col1:

            st.markdown("### ✅ Matched Skills")

            if matched:

                for skill in matched:
                    st.success(f"✓ {skill}")

            else:

                st.warning("No matching skills found.")

        with col2:

            st.markdown("### ❌ Missing Skills")

            if missing:

                for skill in missing:
                    st.error(f"✗ {skill}")

            else:

                st.success("No missing skills identified.")

        # SKILL DISTRIBUTION CHART

        if matched or missing:

            fig = go.Figure(
                data=[
                    go.Pie(
                        labels=[
                            "Matched Skills",
                            "Missing Skills"
                        ],
                        values=[
                            len(matched),
                            len(missing)
                        ],
                        hole=0.55,
                        textinfo="label+value+percent",
                        marker=dict(
                            line=dict(
                                color="#101a3d",
                                width=3
                            )
                        )
                    )
                ]
            )

            fig.update_layout(
                title="Skill Distribution",
                height=400,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                title_font_color="white",
                legend=dict(font=dict(color="white"))
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # EXTRACTED SKILLS

        st.markdown("---")
        st.markdown("## 🧠 Extracted Resume Skills")

        resume_skills = match.get("resume_skills", [])

        if resume_skills:
            st.write(", ".join(resume_skills))
        else:
            st.warning("No technical skills detected.")

        # --------------------------------------------------
        # PERSONALIZED RECOMMENDATIONS
        # --------------------------------------------------

        st.markdown("---")
        st.markdown("## 🚀 Personalized Recommendations")

        a, b, c, d = st.columns(4)

        a.metric("Total", summary["total_recommendations"])
        b.metric("High Priority", summary["high_priority"])
        c.metric("Medium Priority", summary["medium_priority"])
        d.metric("Low Priority", summary["low_priority"])

        for rec in recommendations:

            recommendation_html = f"""<div class="recommendation-card">
<h4 style="color:#93c5fd;">{escape(str(rec['title']))}</h4>
<p style="color:#cbd5e1;">{escape(str(rec['description']))}</p>
<p style="color:#ffffff;"><b>Suggestion:</b> {escape(str(rec['suggestion']))}</p>
<span style="background:#4c1d95;padding:5px 12px;border-radius:20px;font-size:12px;color:#ffffff;">{escape(str(rec['priority']))} Priority</span>
</div>"""

            st.markdown(
                recommendation_html,
                unsafe_allow_html=True
            )

        # RESUME ENHANCEMENT ANALYSIS

        st.markdown("---")

        st.markdown(
            "## ✨ AI-Powered Resume Enhancement Suggestions"
        )

        st.markdown(
            """
            <p style="color:#bdc8e8;">
            Improve your resume content, project descriptions,
            achievements and professional presentation.
            </p>
            """,
            unsafe_allow_html=True
        )

        # PROFESSIONAL SUMMARY

        st.markdown("### 👤 Professional Summary Analysis")

        summary_analysis = enhancement["summary_analysis"]

        if summary_analysis["status"] == "Found":
            st.success(summary_analysis["message"])
        else:
            st.warning(summary_analysis["message"])

        with st.container(border=True):

            for suggestion in summary_analysis["suggestions"]:
                st.markdown(f"💡 {suggestion}")

        # PROJECT DESCRIPTION

        st.markdown("### 💻 Project Description Analysis")

        project_analysis = enhancement["project_analysis"]

        if project_analysis["status"] == "Found":
            st.success(project_analysis["message"])
        else:
            st.warning(project_analysis["message"])

        with st.container(border=True):

            for suggestion in project_analysis["suggestions"]:
                st.markdown(f"💡 {suggestion}")

        # WEAK BULLET POINTS

        st.markdown("### ⚠️ Weak Bullet Point Detection")

        weak_points = enhancement["weak_bullet_points"]

        if weak_points:

            st.warning(
                f"{len(weak_points)} potentially weak phrases detected."
            )

            for point in weak_points:

                st.markdown(
                    f"""
                    <div class="enhancement-card">
                        <p style="color:#fca5a5;">
                            ⚠️ {escape(str(point))}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.info(
                "Improvement Tip: Replace vague descriptions with "
                "specific actions, technologies and genuine outcomes."
            )

        else:

            st.success(
                "No common weak phrases were detected."
            )

        # ACTION VERBS

        st.markdown("### 🚀 Action Verb Suggestions")

        action_verbs = enhancement["action_verbs"]

        av1, av2 = st.columns(2)

        with av1:

            st.markdown("#### ✅ Action Verbs Found")

            if action_verbs["found_verbs"]:
                st.write(", ".join(action_verbs["found_verbs"]))
            else:
                st.info("No listed action verbs were detected.")

        with av2:

            st.markdown("#### 💡 Suggested Action Verbs")

            st.write(
                ", ".join(action_verbs["suggested_verbs"])
            )

        st.caption(
            "Use action verbs only when they accurately describe "
            "your actual responsibilities."
        )

        # ACHIEVEMENT ANALYSIS

        st.markdown("### 🏆 Achievement Analysis")

        achievement = enhancement["achievement_analysis"]

        ach1, ach2 = st.columns(2)

        with ach1:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">
                    {achievement['achievement_count']}
                </div>
                <div class="metric-label">
                    Measurable Details Detected
                </div>
            </div>
            """, unsafe_allow_html=True)

        with ach2:

            st.markdown("""
            <div class="metric-card">
                <div class="metric-number">📈</div>
                <div class="metric-label">
                    Achievement Improvement
                </div>
            </div>
            """, unsafe_allow_html=True)

        for suggestion in achievement["suggestions"]:
            st.info(suggestion)

        # FORMATTING ANALYSIS

        st.markdown("### 🎨 Resume Formatting Recommendations")

        formatting = enhancement["formatting_analysis"]

        f1, f2 = st.columns(2)

        with f1:

            st.metric(
                "Non-empty Lines",
                formatting["total_lines"]
            )

        with f2:

            st.metric(
                "Long Lines Detected",
                formatting["long_lines_count"]
            )

        for suggestion in formatting["suggestions"]:
            st.markdown(f"📌 {suggestion}")

        st.caption(
            "Enhancement results are based on predefined text patterns "
            "and rules. They provide guidance rather than automatic "
            "rewriting or verification of resume claims."
        )

        # PDF REPORT

        st.markdown("---")

        st.markdown(
            "## 📥 Download Complete Analysis Report"
        )

        pdf_file = create_pdf_report(
            match,
            score,
            recommendations,
            quality,
            enhancement
        )

        st.download_button(
            label="📄 Download Complete PDF Report",
            data=pdf_file,
            file_name="AI_Resume_Analysis_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

        # ANALYZE ANOTHER RESUME

        if st.button(
            "🔄 Analyze Another Resume",
            use_container_width=True
        ):

            st.session_state.analysis_result = None
            st.session_state.resume_text = None
            st.session_state.resume_name = None

            st.session_state.upload_version += 1

            st.rerun()

        st.markdown("""
        <div class="footer">
            AI Resume Analyzer | Analysis powered by Python and Machine Learning
            <br>
            © 2026 AI Resume Analyzer
        </div>
        """, unsafe_allow_html=True)

# ==================================================
# RESUME COMPARISON PDF REPORT
# ==================================================

def generate_comparison_pdf(previous_record, latest_record):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=(8.5 * inch, 11 * inch),
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#1565C0"),
        alignment=1,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "ReportHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#1565C0"),
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = styles["Normal"]

    elements = []

    # GET SCORES

    previous_match = float(previous_record[3] or 0)
    latest_match = float(latest_record[3] or 0)

    previous_quality = float(previous_record[4] or 0)
    latest_quality = float(latest_record[4] or 0)

    match_difference = latest_match - previous_match
    quality_difference = latest_quality - previous_quality

    # TITLE

    elements.append(
        Paragraph(
            "AI RESUME ANALYZER",
            title_style
        )
    )

    elements.append(
        Paragraph(
            "Resume Version Comparison Report",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 20))

    # RESUME DETAILS

    elements.append(
        Paragraph("1. Resume Details", heading_style)
    )

    details_data = [
        ["Details", "Previous Analysis", "Latest Analysis"],
        [
            "Resume Name",
            Paragraph(escape(str(previous_record[1])), normal_style),
            Paragraph(escape(str(latest_record[1])), normal_style)
        ],
        [
            "Job Role",
            Paragraph(escape(str(previous_record[2])), normal_style),
            Paragraph(escape(str(latest_record[2])), normal_style)
        ],
        [
            "Analysis Date",
            str(previous_record[5]),
            str(latest_record[5])
        ]
    ]

    details_table = Table(
        details_data,
        colWidths=[1.4 * inch, 2.5 * inch, 2.5 * inch]
    )

    details_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1565C0")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ])
    )

    elements.append(details_table)

    # SCORE COMPARISON

    elements.append(
        Paragraph("2. Score Comparison", heading_style)
    )

    score_data = [
        ["Metric", "Previous", "Latest", "Difference"],
        [
            "Match Score",
            f"{previous_match:.1f}%",
            f"{latest_match:.1f}%",
            f"{match_difference:+.1f} pp"
        ],
        [
            "Resume Quality",
            f"{previous_quality:.1f}%",
            f"{latest_quality:.1f}%",
            f"{quality_difference:+.1f} pp"
        ]
    ]

    score_table = Table(
        score_data,
        colWidths=[
            1.8 * inch,
            1.5 * inch,
            1.5 * inch,
            1.6 * inch
        ]
    )

    score_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1565C0")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#EAF3FF")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 9),
            ("ALIGN", (1, 1), (-1, -1), "CENTER")
        ])
    )

    elements.append(score_table)

    # BAR CHART

    elements.append(
        Paragraph("3. Visual Score Comparison", heading_style)
    )

    drawing = Drawing(450, 240)

    chart = VerticalBarChart()

    chart.x = 55
    chart.y = 45
    chart.width = 340
    chart.height = 150

    chart.data = [
        [previous_match, latest_match],
        [previous_quality, latest_quality]
    ]

    chart.categoryAxis.categoryNames = [
        "Match Score",
        "Resume Quality"
    ]

    chart.valueAxis.valueMin = 0
    chart.valueAxis.valueMax = 100
    chart.valueAxis.valueStep = 20

    chart.groupSpacing = 15
    chart.barSpacing = 5

    chart.bars[0].fillColor = colors.HexColor("#64B5F6")
    chart.bars[1].fillColor = colors.HexColor("#1565C0")

    drawing.add(chart)

    elements.append(drawing)

    elements.append(
        Paragraph(
            "Blue bars represent the Previous Analysis and Latest Analysis.",
            normal_style
        )
    )

    # IMPROVEMENT SUMMARY

    elements.append(
        Paragraph("4. Overall Improvement Summary", heading_style)
    )

    if match_difference > 0:
        match_text = (
            f"Match Score improved by {match_difference:.1f} "
            "percentage points."
        )
    elif match_difference < 0:
        match_text = (
            f"Match Score decreased by {abs(match_difference):.1f} "
            "percentage points."
        )
    else:
        match_text = "Match Score remained unchanged."

    if quality_difference > 0:
        quality_text = (
            f"Resume Quality improved by {quality_difference:.1f} "
            "percentage points."
        )
    elif quality_difference < 0:
        quality_text = (
            f"Resume Quality decreased by {abs(quality_difference):.1f} "
            "percentage points."
        )
    else:
        quality_text = "Resume Quality remained unchanged."

    elements.append(
        Paragraph(match_text, normal_style)
    )

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(quality_text, normal_style)
    )

    elements.append(Spacer(1, 15))

    if match_difference > 0 and quality_difference > 0:

        summary = (
            "Excellent! Both Match Score and Resume Quality "
            "have improved in the latest analysis."
        )

    elif match_difference < 0 and quality_difference < 0:

        summary = (
            "Both scores have decreased. Review your resume "
            "and improve its content and relevant skills."
        )

    elif match_difference == 0 and quality_difference == 0:

        summary = "There is no change in either score."

    else:

        summary = (
            "Mixed results: one score improved while the other "
            "changed differently."
        )

    elements.append(
        Paragraph(
            f"<b>Final Result:</b> {summary}",
            normal_style
        )
    )

    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Generated by AI Resume Analyzer",
            styles["Italic"]
        )
    )

    # GENERATE PDF

    doc.build(elements)

    buffer.seek(0)

    return buffer
# ==================================================
# ANALYSIS HISTORY PAGE
# ==================================================

def history_page():

    render_sidebar()

    st.markdown(
        '<h1 class="main-title">📚 Analysis History</h1>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">'
        'View and manage your previously analyzed resumes.'
        '</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    # GET HISTORY RECORDS

    history = get_all_history()

    if not history:

        st.info(
            "No analysis history found. Analyze your first resume "
            "to see it here."
        )

        if st.button(
            "🚀 Analyze Your First Resume",
            use_container_width=True
        ):

            st.session_state.page = "dashboard"
            st.rerun()

        return

    # HISTORY STATISTICS

    total_analyses = len(history)

    average_match = sum(
        float(record[3] or 0)
        for record in history
    ) / total_analyses

    average_quality = sum(
        float(record[4] or 0)
        for record in history
    ) / total_analyses

    st.markdown("## 📊 History Overview")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{total_analyses}</div>
            <div class="metric-label">Total Analyses</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{average_match:.1f}%</div>
            <div class="metric-label">Average Match Score</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{average_quality:.1f}%</div>
            <div class="metric-label">Average Resume Quality</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # HISTORY TABLE

    st.markdown("## 📋 Previous Resume Analyses")

    history_data = []

    for record in history:

        history_data.append({
            "ID": record[0],
            "Resume Name": record[1],
            "Job Role": record[2],
            "Match Score": f"{float(record[3] or 0):.1f}%",
            "Quality Score": f"{float(record[4] or 0):.1f}%",
            "Analysis Date": record[5]
        })

    history_df = pd.DataFrame(history_data)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")


    # VIEW ANALYSIS DETAILS

    st.markdown("## 🔍 View Analysis Details")

    record_ids = [record[0] for record in history]

    selected_id = st.selectbox(
        "Select an analysis ID",
        record_ids,
        key="history_view_id"
    )

    if st.button(
        "👁️ View Selected Analysis",
        use_container_width=True
    ):

        selected_record = get_analysis_by_id(selected_id)

        if selected_record:
            st.session_state.selected_history_record = selected_record
        else:
            st.warning("Selected analysis record was not found.")

    if st.session_state.get("selected_history_record"):

        selected_record = st.session_state.selected_history_record

        st.markdown("### 📄 Selected Analysis Information")

        d1, d2 = st.columns(2)

        with d1:

            with st.container(border=True):

                st.subheader("📄 Resume Information")

                st.caption("Resume Name")
                st.write(str(selected_record[1]))

                st.divider()

                st.caption("Job Role")
                st.write(str(selected_record[2]))

        with d2:

            with st.container(border=True):

                st.subheader("📊 Analysis Scores")

                st.metric(
                    label="Match Score",
                    value=f"{float(selected_record[3] or 0):.1f}%"
                )

                st.metric(
                    label="Resume Quality",
                    value=f"{float(selected_record[4] or 0):.1f}%"
                )

        st.caption(
            f"📅 Analysis Date: {selected_record[5]}"
        )

    st.markdown("---")
    
    # ==================================================
    # RESUME VERSION COMPARISON
    # ==================================================

    st.markdown("---")

    st.markdown("## 🔄 Compare Resume Analyses")

    st.write(
        "Select two previously analyzed resumes to compare "
        "their Match Scores and Resume Quality."
    )

    if len(history) < 2:

        st.info(
            "You need at least two analysis records to compare resumes. "
            "Analyze another resume to unlock this feature."
        )

    else:

        # Store all records using their IDs
        record_map = {
            record[0]: record
            for record in history
        }

        record_ids = [record[0] for record in history]

        def format_history_option(record_id):

            record = record_map[record_id]

            return (
                f"ID {record[0]} | {record[1]} | "
                f"{record[2]} | {record[5]}"
            )

        st.markdown("### 📂 Select Analysis Records")

        col1, col2 = st.columns(2)

        with col1:

            previous_id = st.selectbox(
                "Previous Analysis",
                record_ids,
                index=len(record_ids) - 1,
                format_func=format_history_option,
                key="compare_previous_id"
            )

        with col2:

            latest_id = st.selectbox(
                "Latest Analysis",
                record_ids,
                index=0,
                format_func=format_history_option,
                key="compare_latest_id"
            )

        if st.button(
            "📊 Compare Analyses",
            use_container_width=True
        ):

            if previous_id == latest_id:

                st.warning(
                    "Please select two different analysis records."
                )

            else:

                previous_record = record_map[previous_id]
                latest_record = record_map[latest_id]

                previous_match = float(previous_record[3] or 0)
                latest_match = float(latest_record[3] or 0)

                previous_quality = float(previous_record[4] or 0)
                latest_quality = float(latest_record[4] or 0)

                match_difference = latest_match - previous_match

                quality_difference = latest_quality - previous_quality

                st.session_state.comparison_result = {
                    "previous": previous_record,
                    "latest": latest_record,
                    "match_difference": match_difference,
                    "quality_difference": quality_difference
                }

        # DISPLAY COMPARISON RESULTS

        if st.session_state.get("comparison_result"):

            result = st.session_state.comparison_result

            previous_record = result["previous"]
            latest_record = result["latest"]

            previous_match = float(previous_record[3] or 0)
            latest_match = float(latest_record[3] or 0)

            previous_quality = float(previous_record[4] or 0)
            latest_quality = float(latest_record[4] or 0)

            match_difference = result["match_difference"]
            quality_difference = result["quality_difference"]

            st.markdown("---")

            st.markdown("### 📈 Comparison Results")

            st.caption(
                f"Previous: {previous_record[1]} | "
                f"Latest: {latest_record[1]}"
            )

            # SCORE COMPARISON

            c1, c2 = st.columns(2)

            with c1:

                st.metric(
                    "Match Score",
                    f"{latest_match:.1f}%",
                    delta=f"{match_difference:+.1f} percentage points"
                )

            with c2:

                st.metric(
                    "Resume Quality",
                    f"{latest_quality:.1f}%",
                    delta=f"{quality_difference:+.1f} percentage points"
                )

            # BAR CHART

            st.markdown("### 📊 Visual Score Comparison")

            comparison_df = pd.DataFrame(
                {
                    "Previous Analysis": [
                        previous_match,
                        previous_quality
                    ],
                    "Latest Analysis": [
                        latest_match,
                        latest_quality
                    ]
                },
                index=[
                    "Match Score",
                    "Resume Quality"
                ]
            )

            st.bar_chart(
                comparison_df,
                y_label="Score (%)",
                height=350
            )

            # IMPROVEMENT SUMMARY

            st.markdown("### 📝 Overall Improvement Summary")

            if match_difference > 0:

                st.success(
                    f"✅ Match Score improved by "
                    f"{match_difference:.1f} percentage points."
                )

            elif match_difference < 0:

                st.warning(
                    f"⚠️ Match Score decreased by "
                    f"{abs(match_difference):.1f} percentage points."
                )

            else:

                st.info("Match Score remained unchanged.")

            if quality_difference > 0:

                st.success(
                    f"✅ Resume Quality improved by "
                    f"{quality_difference:.1f} percentage points."
                )

            elif quality_difference < 0:

                st.warning(
                    f"⚠️ Resume Quality decreased by "
                    f"{abs(quality_difference):.1f} percentage points."
                )

            else:

                st.info("Resume Quality remained unchanged.")

            # FINAL RESULT

            if match_difference > 0 and quality_difference > 0:

                st.success(
                    "🎉 Excellent! Both your Job Match Score "
                    "and Resume Quality have improved."
                )

            elif match_difference < 0 and quality_difference < 0:

                st.warning(
                    "Both scores have decreased. Review your resume "
                    "and improve its skills and content."
                )

            elif match_difference == 0 and quality_difference == 0:

                st.info(
                    "There is no change in either score."
                )

            else:

                st.info(
                    "Your resume has shown mixed results. "
                    "One score improved while the other changed differently."
                )

            st.caption(
                "Note: Score differences are calculated in percentage points."
            )
            
                        # DOWNLOAD COMPARISON PDF

            st.markdown("---")

            st.markdown("### 📥 Download Comparison Report")

            comparison_pdf = generate_comparison_pdf(
                previous_record,
                latest_record
            )

            st.download_button(
                label="📄 Download Comparison PDF",
                data=comparison_pdf,
                file_name="Resume_Comparison_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )


    # DELETE INDIVIDUAL RECORD

    st.markdown("## 🗑️ Delete Analysis Record")

    delete_id = st.selectbox(
        "Choose the record you want to delete",
        record_ids,
        key="history_delete_id"
    )

    if st.button(
        "🗑️ Delete Selected Record",
        use_container_width=True
    ):

        deleted = delete_analysis(delete_id)

        if deleted:

            if (
                st.session_state.get("selected_history_record")
                and st.session_state.selected_history_record[0] == delete_id
            ):

                del st.session_state.selected_history_record

            st.success("Selected analysis record deleted successfully!")

            st.rerun()

        else:

            st.error("Unable to delete the selected record.")

    st.markdown("---")

    # CLEAR ALL HISTORY

    st.markdown("## ⚠️ Clear All History")

    confirm_clear = st.checkbox(
        "I understand that this will permanently delete all analysis history."
    )

    if st.button(
        "🚨 Clear All History",
        use_container_width=True,
        disabled=not confirm_clear
    ):

        clear_all_history()

        if "selected_history_record" in st.session_state:
            del st.session_state.selected_history_record

        st.success("All analysis history has been cleared!")

        st.rerun()

    st.markdown("""
    <div class="footer">
        AI Resume Analyzer | Analysis History
        <br>
        © 2026 AI Resume Analyzer
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# APPLICATION ROUTING
# ==================================================

if st.session_state.page == "home":

    home_page()

elif st.session_state.page == "history":

    history_page()

else:

    dashboard_page()