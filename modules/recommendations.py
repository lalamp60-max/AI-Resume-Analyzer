def generate_recommendations(
    job_match_result,
    resume_score_result
):
    """
    Generate resume improvement recommendations
    based on job matching and scoring results.
    """

    recommendations = []

    missing_skills = job_match_result.get(
        "missing_skills", []
    )

    matched_skills = job_match_result.get(
        "matched_skills", []
    )

    skill_match = job_match_result.get(
        "skill_match_percentage", 0
    )

    keyword_match = job_match_result.get(
        "keyword_match_percentage", 0
    )

    text_similarity = job_match_result.get(
        "text_similarity_percentage", 0
    )

    final_score = resume_score_result.get(
        "final_score", 0
    )

    job_role = job_match_result.get(
        "job_role", "Selected Job Role"
    )

    # 1. Missing skills recommendations
    if missing_skills:

        recommendations.append({
            "category": "Technical Skills",
            "priority": "High",
            "title": "Improve Missing Technical Skills",
            "description": (
                "Your resume does not currently mention "
                "some skills required for this role."
            ),
            "suggestion": (
                "Consider learning and practicing: "
                + ", ".join(missing_skills[:8])
            )
        })

    # 2. Existing strengths
    if matched_skills:

        recommendations.append({
            "category": "Strengths",
            "priority": "Low",
            "title": "Highlight Your Existing Skills",
            "description": (
                "Your resume already contains relevant "
                "technical skills."
            ),
            "suggestion": (
                "Highlight these skills in your "
                "professional summary and project descriptions: "
                + ", ".join(matched_skills)
            )
        })

    # 3. Skill match improvement
    if skill_match < 60:

        recommendations.append({
            "category": "Skill Development",
            "priority": "High",
            "title": "Increase Technical Skill Coverage",
            "description": (
                "Your technical skill match percentage "
                "is currently below 60%."
            ),
            "suggestion": (
                f"Prepare for the {job_role} role by "
                "building practical knowledge of relevant "
                "technologies."
            )
        })

    # 4. Keyword recommendations
    if keyword_match < 60:

        recommendations.append({
            "category": "Keywords",
            "priority": "Medium",
            "title": "Improve Job Description Keywords",
            "description": (
                "Some important job-related keywords "
                "are missing from your resume."
            ),
            "suggestion": (
                "Review the job description and include "
                "relevant keywords naturally wherever "
                "they accurately describe your experience."
            )
        })

    # 5. Content improvement
    if text_similarity < 60:

        recommendations.append({
            "category": "Resume Content",
            "priority": "Medium",
            "title": "Improve Resume Content Relevance",
            "description": (
                "Your resume content has limited similarity "
                "to the selected job description."
            ),
            "suggestion": (
                "Rewrite your professional summary and "
                "project descriptions to emphasize "
                "relevant responsibilities and achievements."
            )
        })

    # 6. Project suggestions
    if skill_match < 70:

        recommendations.append({
            "category": "Projects",
            "priority": "High",
            "title": "Build Relevant Projects",
            "description": (
                "Practical projects can help demonstrate "
                "your technical abilities."
            ),
            "suggestion": (
                "Build one or two projects related to "
                f"{job_role}. Upload your work to GitHub "
                "with clear README documentation."
            )
        })

    # 7. Final resume improvement
    if final_score < 70:

        recommendations.append({
            "category": "Overall Improvement",
            "priority": "Medium",
            "title": "Optimize Your Resume",
            "description": (
                "Your resume can be better aligned "
                "with the target job."
            ),
            "suggestion": (
                "Use clear section headings, concise bullet "
                "points, measurable project achievements, "
                "and relevant technical skills."
            )
        })

    # 8. Positive feedback
    if final_score >= 85:

        recommendations.append({
            "category": "Positive Feedback",
            "priority": "Low",
            "title": "Strong Job Alignment",
            "description": (
                "Your resume demonstrates strong alignment "
                "with the selected job requirements."
            ),
            "suggestion": (
                "Continue updating your resume with "
                "recent projects, certifications, "
                "and measurable achievements."
            )
        })

    return recommendations


def get_recommendation_summary(recommendations):
    """
    Generate a summary of recommendations.
    """

    summary = {
        "total_recommendations": len(recommendations),
        "high_priority": 0,
        "medium_priority": 0,
        "low_priority": 0
    }

    for recommendation in recommendations:

        priority = recommendation["priority"]

        if priority == "High":
            summary["high_priority"] += 1

        elif priority == "Medium":
            summary["medium_priority"] += 1

        elif priority == "Low":
            summary["low_priority"] += 1

    return summary