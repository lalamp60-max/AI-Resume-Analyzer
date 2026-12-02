import re


# --------------------------------------------------
# ACTION VERBS DATABASE
# --------------------------------------------------

ACTION_VERBS = [
    "Developed",
    "Designed",
    "Implemented",
    "Created",
    "Built",
    "Optimized",
    "Managed",
    "Analyzed",
    "Automated",
    "Integrated",
    "Improved",
    "Led",
    "Engineered",
    "Delivered",
    "Configured",
    "Maintained",
    "Tested",
    "Deployed",
    "Collaborated",
    "Executed"
]


# --------------------------------------------------
# WEAK WORDS DATABASE
# --------------------------------------------------

WEAK_WORDS = [
    "worked on",
    "helped",
    "responsible for",
    "participated in",
    "involved in",
    "did",
    "made",
    "good knowledge",
    "basic knowledge",
    "familiar with"
]


# --------------------------------------------------
# PROFESSIONAL SUMMARY ANALYSIS
# --------------------------------------------------

def analyze_professional_summary(resume_text):

    text = resume_text.lower()

    summary_patterns = [
        r"professional summary",
        r"career objective",
        r"summary",
        r"profile summary",
        r"objective"
    ]

    summary_found = False

    for pattern in summary_patterns:

        if re.search(pattern, text):

            summary_found = True
            break

    if not summary_found:

        return {
            "status": "Missing",
            "message": "Professional summary was not detected.",
            "suggestions": [
                "Add a professional summary at the beginning of your resume.",
                "Mention your education, technical skills and career interests.",
                "Keep your summary concise and relevant to your target job."
            ]
        }

    return {
        "status": "Found",
        "message": "Professional summary section was detected.",
        "suggestions": [
            "Keep your summary between 3 and 5 concise lines.",
            "Highlight your strongest technical skills.",
            "Mention relevant projects and practical experience.",
            "Customize your summary according to the target job."
        ]
    }


# --------------------------------------------------
# PROJECT DESCRIPTION ANALYSIS
# --------------------------------------------------

def analyze_project_descriptions(resume_text):

    text = resume_text.lower()

    project_patterns = [
        r"projects",
        r"academic projects",
        r"personal projects",
        r"project experience"
    ]

    project_found = any(
        re.search(pattern, text)
        for pattern in project_patterns
    )

    if not project_found:

        return {
            "status": "Missing",
            "message": "Project section was not detected.",
            "suggestions": [
                "Add an academic or personal projects section.",
                "Include projects related to your target job role.",
                "Mention technologies used in each project.",
                "Explain your contribution and project outcome."
            ]
        }

    return {
        "status": "Found",
        "message": "Project section was detected.",
        "suggestions": [
            "Explain the main problem solved by each project.",
            "Mention the technologies and tools used.",
            "Describe your individual contribution.",
            "Include measurable results wherever accurate.",
            "Add GitHub links when available."
        ]
    }


# --------------------------------------------------
# WEAK BULLET POINT DETECTION
# --------------------------------------------------

def detect_weak_bullet_points(resume_text):

    lines = resume_text.splitlines()

    weak_points = []

    for line in lines:

        cleaned_line = line.strip()

        if len(cleaned_line) < 15:
            continue

        lower_line = cleaned_line.lower()

        if any(
            word in lower_line
            for word in WEAK_WORDS
        ):

            weak_points.append(cleaned_line)

    return weak_points[:15]


# --------------------------------------------------
# ACTION VERB SUGGESTIONS
# --------------------------------------------------

def suggest_action_verbs(resume_text):

    text = resume_text.lower()

    found_verbs = []

    for verb in ACTION_VERBS:

        if re.search(
            r"\b" + re.escape(verb.lower()) + r"\b",
            text
        ):

            found_verbs.append(verb)

    missing_verbs = [
        verb
        for verb in ACTION_VERBS
        if verb not in found_verbs
    ]

    return {
        "found_verbs": found_verbs,
        "suggested_verbs": missing_verbs[:10]
    }


# --------------------------------------------------
# ACHIEVEMENT ANALYSIS
# --------------------------------------------------

def analyze_achievements(resume_text):

    text = resume_text.lower()

    number_patterns = [
        r"\b\d+\s*%",
        r"\b\d+\+?\s*(?:years?|months?)\b",
        r"\b\d+\+?\s*(?:users?|customers?|projects?|records?)\b",
        r"\b\d+(?:\.\d+)?\s*(?:hours?|days?|seconds?)\b"
    ]

    achievement_count = 0

    for pattern in number_patterns:

        matches = re.findall(
            pattern,
            text
        )

        achievement_count += len(matches)

    if achievement_count == 0:

        suggestions = [
            "Add measurable results to your project descriptions.",
            "Mention the number of users, records or tasks handled when accurate.",
            "Include performance improvements using genuine measurements.",
            "Mention project completion outcomes."
        ]

    else:

        suggestions = [
            "Good! Your resume contains measurable details.",
            "Explain the context behind your numerical achievements.",
            "Highlight the impact of your work.",
            "Ensure every number is accurate and verifiable."
        ]

    return {
        "achievement_count": achievement_count,
        "suggestions": suggestions
    }


# --------------------------------------------------
# RESUME FORMATTING ANALYSIS
# --------------------------------------------------

def analyze_resume_formatting(resume_text):

    lines = resume_text.splitlines()

    non_empty_lines = [
        line.strip()
        for line in lines
        if line.strip()
    ]

    long_lines = [
        line
        for line in non_empty_lines
        if len(line) > 180
    ]

    formatting_suggestions = []

    if len(non_empty_lines) < 15:

        formatting_suggestions.append(
            "Your resume text appears short. "
            "Ensure all relevant sections are included."
        )

    if long_lines:

        formatting_suggestions.append(
            "Some lines are very long. "
            "Use concise bullet points for better readability."
        )

    if len(non_empty_lines) >= 15:

        formatting_suggestions.append(
            "Maintain consistent spacing between resume sections."
        )

    formatting_suggestions.extend([
        "Use clear and consistent section headings.",
        "Choose a professional and readable font.",
        "Keep bullet points concise.",
        "Use consistent date and heading formats.",
        "Avoid unnecessary graphics and decorative elements."
    ])

    return {
        "total_lines": len(non_empty_lines),
        "long_lines_count": len(long_lines),
        "suggestions": formatting_suggestions
    }


# --------------------------------------------------
# MAIN RESUME ENHANCEMENT ANALYSIS
# --------------------------------------------------

def analyze_resume_enhancement(resume_text):

    if not resume_text or not resume_text.strip():

        raise ValueError(
            "Resume text cannot be empty."
        )

    summary_analysis = analyze_professional_summary(
        resume_text
    )

    project_analysis = analyze_project_descriptions(
        resume_text
    )

    weak_points = detect_weak_bullet_points(
        resume_text
    )

    action_verbs = suggest_action_verbs(
        resume_text
    )

    achievements = analyze_achievements(
        resume_text
    )

    formatting = analyze_resume_formatting(
        resume_text
    )

    return {

        "summary_analysis": summary_analysis,

        "project_analysis": project_analysis,

        "weak_bullet_points": weak_points,

        "action_verbs": action_verbs,

        "achievement_analysis": achievements,

        "formatting_analysis": formatting

    }