def calculate_resume_score(job_match_result):
    """
    Calculate the final estimated resume match score.

    Scoring weights:
    - Skill Match: 50%
    - Text Similarity: 30%
    - Keyword Match: 20%

    Returns:
        Dictionary containing score and performance analysis.
    """

    if not isinstance(job_match_result, dict):
        raise ValueError("Invalid job match result.")

    required_fields = [
        "skill_match_percentage",
        "text_similarity_percentage",
        "keyword_match_percentage",
        "matched_skills",
        "missing_skills"
    ]

    for field in required_fields:
        if field not in job_match_result:
            raise ValueError(
                f"Missing required field: {field}"
            )

    skill_match = float(
        job_match_result["skill_match_percentage"]
    )

    text_similarity = float(
        job_match_result["text_similarity_percentage"]
    )

    keyword_match = float(
        job_match_result["keyword_match_percentage"]
    )

    # Validate percentages
    for value in [
        skill_match,
        text_similarity,
        keyword_match
    ]:
        if not 0 <= value <= 100:
            raise ValueError(
                "All match percentages must be between 0 and 100."
            )

    # Weighted score calculation
    final_score = (
        skill_match * 0.50
        + text_similarity * 0.30
        + keyword_match * 0.20
    )

    final_score = round(final_score, 2)

    # Performance category
    if final_score >= 85:
        category = "Excellent"
        message = "Your resume has a strong match with the job requirements."

    elif final_score >= 70:
        category = "Very Good"
        message = "Your resume matches most of the job requirements."

    elif final_score >= 50:
        category = "Good"
        message = "Your resume has a reasonable match, but some improvements are needed."

    elif final_score >= 30:
        category = "Needs Improvement"
        message = "Your resume needs more relevant skills and keywords."

    else:
        category = "Low Match"
        message = "Your resume currently has limited alignment with the selected job."

    matched_skills = job_match_result["matched_skills"]
    missing_skills = job_match_result["missing_skills"]

    # Strengths
    strengths = []

    if skill_match >= 70:
        strengths.append(
            "Strong technical skill coverage."
        )

    if text_similarity >= 60:
        strengths.append(
            "Good content relevance to the job description."
        )

    if keyword_match >= 60:
        strengths.append(
            "Good job-related keyword coverage."
        )

    if matched_skills:
        strengths.append(
            f"You have {len(matched_skills)} matching technical skills."
        )

    if not strengths:
        strengths.append(
            "Your resume has opportunities for improvement."
        )

    # Improvement areas
    improvement_areas = []

    if missing_skills:
        improvement_areas.append(
            "Review the missing skills and add them only if you genuinely possess them."
        )

    if keyword_match < 60:
        improvement_areas.append(
            "Include relevant job-description keywords naturally in your resume."
        )

    if text_similarity < 60:
        improvement_areas.append(
            "Improve your project descriptions and experience details to better reflect the target role."
        )

    if skill_match < 60:
        improvement_areas.append(
            "Highlight relevant technical skills and practical project experience."
        )

    return {
        "final_score": final_score,
        "category": category,
        "message": message,
        "strengths": strengths,
        "improvement_areas": improvement_areas,
        "matched_skills_count": len(matched_skills),
        "missing_skills_count": len(missing_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "score_breakdown": {
            "skill_match": skill_match,
            "text_similarity": text_similarity,
            "keyword_match": keyword_match
        }
    }