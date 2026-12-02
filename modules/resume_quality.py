import re


def analyze_resume_quality(resume_text):
    """
    Analyze resume structure and identify important sections.
    """

    if not isinstance(resume_text, str) or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    text = resume_text.lower()

    sections = {
        "Contact Information": {
            "patterns": [
                r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",
                r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b"
            ],
            "description": "Email address or phone number"
        },

        "Education": {
            "patterns": [
                r"\beducation\b",
                r"\bacademic qualifications\b",
                r"\bqualification\b",
                r"\bbachelor\b",
                r"\bb\.?tech\b",
                r"\bm\.?tech\b",
                r"\bdegree\b",
                r"\buniversity\b",
                r"\bcollege\b"
            ],
            "description": "Education and academic qualifications"
        },

        "Technical Skills": {
            "patterns": [
                r"\btechnical skills\b",
                r"\bskills\b",
                r"\bprogramming languages\b",
                r"\btechnologies\b",
                r"\btools and technologies\b"
            ],
            "description": "Technical skills and technologies"
        },

        "Projects": {
            "patterns": [
                r"\bprojects\b",
                r"\bacademic projects\b",
                r"\bpersonal projects\b",
                r"\bproject experience\b"
            ],
            "description": "Academic or personal projects"
        },

        "Work Experience": {
            "patterns": [
                r"\bwork experience\b",
                r"\bprofessional experience\b",
                r"\bemployment history\b",
                r"\bwork history\b",
                r"\bprofessional background\b"
            ],
            "description": "Internships or professional experience"
        },

        "Certifications": {
            "patterns": [
                r"\bcertifications\b",
                r"\bcertificates\b",
                r"\bprofessional certifications\b",
                r"\bcourses completed\b"
            ],
            "description": "Courses and professional certifications"
        },

        "Professional Summary": {
            "patterns": [
                r"\bprofessional summary\b",
                r"\bcareer objective\b",
                r"\bprofile summary\b",
                r"\bobjective\b",
                r"\babout me\b",
                r"\bsummary\b"
            ],
            "description": "Professional summary or career objective"
        }
    }

    results = {}

    for section, details in sections.items():

        found = False

        for pattern in details["patterns"]:

            if re.search(pattern, text):
                found = True
                break

        results[section] = {
            "status": "Found" if found else "Not Found",
            "description": details["description"]
        }

    total_sections = len(results)

    found_sections = sum(
        1
        for details in results.values()
        if details["status"] == "Found"
    )

    completeness_percentage = round(
        (found_sections / total_sections) * 100,
        2
    )

    missing_sections = [
        section
        for section, details in results.items()
        if details["status"] == "Not Found"
    ]

    if completeness_percentage >= 85:
        category = "Excellent"

    elif completeness_percentage >= 70:
        category = "Very Good"

    elif completeness_percentage >= 50:
        category = "Good"

    else:
        category = "Needs Improvement"

    recommendations = []

    for section in missing_sections:

        recommendations.append(
            f"Consider adding a {section} section if it is relevant to your profile."
        )

    if not missing_sections:

        recommendations.append(
            "All the checked resume sections were detected."
        )

    return {
        "sections": results,
        "total_sections": total_sections,
        "found_sections": found_sections,
        "missing_sections": missing_sections,
        "completeness_percentage": completeness_percentage,
        "category": category,
        "recommendations": recommendations
    }