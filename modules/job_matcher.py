import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from modules.skill_extractor import (
    extract_skills,
    load_skills_database
)


def calculate_text_similarity(resume_text, job_description):
    """Calculate text similarity using TF-IDF and Cosine Similarity."""

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        return round(float(similarity) * 100, 2)

    except ValueError:
        return 0.0


def get_role_required_skills(job_role, skills_database=None):
    """Get all skills associated with a selected job role."""

    if skills_database is None:
        skills_database = load_skills_database()

    if job_role not in skills_database:
        raise ValueError(
            f"Job role '{job_role}' is not available in the database."
        )

    required_skills = set()

    for category, skills in skills_database[job_role].items():

        if isinstance(skills, list):
            required_skills.update(
                skill.strip()
                for skill in skills
                if isinstance(skill, str) and skill.strip()
            )

    return sorted(required_skills, key=str.lower)


def compare_skills(resume_skills, required_skills):
    """Compare resume skills with job-required skills."""

    resume_skill_map = {
        skill.lower(): skill
        for skill in resume_skills
    }

    required_skill_map = {
        skill.lower(): skill
        for skill in required_skills
    }

    matched_skills = [
        required_skill_map[skill]
        for skill in required_skill_map
        if skill in resume_skill_map
    ]

    missing_skills = [
        required_skill_map[skill]
        for skill in required_skill_map
        if skill not in resume_skill_map
    ]

    return {
        "matched_skills": sorted(
            matched_skills,
            key=str.lower
        ),
        "missing_skills": sorted(
            missing_skills,
            key=str.lower
        )
    }


def extract_jd_keywords(job_description, top_n=15):
    """Extract important keywords from a job description."""

    if not job_description.strip():
        return []

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=top_n
    )

    try:
        matrix = vectorizer.fit_transform([job_description])

        feature_names = vectorizer.get_feature_names_out()
        scores = matrix.toarray()[0]

        keyword_scores = sorted(
            zip(feature_names, scores),
            key=lambda item: item[1],
            reverse=True
        )

        return [
            keyword
            for keyword, score in keyword_scores
            if score > 0
        ]

    except ValueError:
        return []


def calculate_keyword_match(resume_text, job_description):
    """Calculate the percentage of JD keywords found in the resume."""

    keywords = extract_jd_keywords(job_description)

    if not keywords:
        return 0.0

    resume_lower = resume_text.lower()

    matched_keywords = []

    for keyword in keywords:

        pattern = (
            r"(?<!\w)"
            + re.escape(keyword.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, resume_lower):
            matched_keywords.append(keyword)

    percentage = (
        len(matched_keywords) / len(keywords)
    ) * 100

    return round(percentage, 2)


def analyze_job_match(
    resume_text,
    job_description,
    job_role=None,
    use_role_skills=False
):
    """
    Analyze resume against a job description.

    use_role_skills:
        True  -> Use all skills from the selected role database.
        False -> Use only skills extracted from the actual job description.
    """

    if not isinstance(resume_text, str) or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not isinstance(job_description, str) or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    # Extract skills from resume
    resume_skills = extract_skills(resume_text)

    # Select required skills based on analysis mode
    if use_role_skills:

        if not job_role:
            raise ValueError(
                "A job role is required for role-based skill matching."
            )

        required_skills = get_role_required_skills(job_role)

        matching_basis = "Complete Job Role Skills Database"

    else:

        required_skills = extract_skills(job_description)

        matching_basis = "Custom Job Description"

    # Compare resume and required skills
    skill_results = compare_skills(
        resume_skills,
        required_skills
    )

    matched_skills = skill_results["matched_skills"]
    missing_skills = skill_results["missing_skills"]

    # Calculate skill match percentage
    if required_skills:

        skill_match = round(
            (len(matched_skills) / len(required_skills)) * 100,
            2
        )

    else:
        skill_match = 0.0

    # Calculate text similarity
    text_similarity = calculate_text_similarity(
        resume_text,
        job_description
    )

    # Calculate keyword match
    keyword_match = calculate_keyword_match(
        resume_text,
        job_description
    )

    # Calculate overall estimated score
    estimated_match_score = round(
        (skill_match * 0.50)
        + (text_similarity * 0.30)
        + (keyword_match * 0.20),
        2
    )

    return {
        "job_role": job_role or "Custom Job Description",
        "matching_basis": matching_basis,
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": skill_match,
        "text_similarity_percentage": text_similarity,
        "keyword_match_percentage": keyword_match,
        "estimated_match_score": estimated_match_score,
        "job_keywords": extract_jd_keywords(job_description)
    }