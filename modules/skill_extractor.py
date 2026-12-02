import json
import re
from pathlib import Path


# Skills database file location
DATABASE_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "skills_database.json"
)


def load_skills_database():
    """
    Load technical skills from JSON database.
    """

    try:
        with open(DATABASE_PATH, "r", encoding="utf-8") as file:
            skills_database = json.load(file)

        return skills_database

    except FileNotFoundError:
        raise FileNotFoundError(
            "Skills database not found. "
            "Please check data/skills_database.json"
        )

    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON format in skills_database.json"
        )


def get_all_skills(skills_database):
    """
    Collect all unique skills from different job roles.
    """

    all_skills = set()

    for role, categories in skills_database.items():

        for category, skills in categories.items():

            if isinstance(skills, list):

                for skill in skills:
                    all_skills.add(skill.strip())

    return sorted(all_skills, key=str.lower)


def extract_skills(resume_text, skills_database=None):
    """
    Identify technical skills from resume text.

    Parameters:
        resume_text: Extracted resume text.
        skills_database: Optional custom skills database.

    Returns:
        List of identified technical skills.
    """

    if not isinstance(resume_text, str) or not resume_text.strip():
        return []

    if skills_database is None:
        skills_database = load_skills_database()

    all_skills = get_all_skills(skills_database)

    # Common abbreviations used in resumes
    aliases = {
        "ML": "Machine Learning",
        "AI": "Artificial Intelligence",
        "NLP": "Natural Language Processing",
        "DL": "Deep Learning",
        "JS": "JavaScript",
        "CI/CD": "CI/CD"
    }

    # Normalize resume text
    normalized_text = resume_text.lower()

    found_skills = set()

    # Search skills from database
    for skill in all_skills:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, normalized_text):
            found_skills.add(skill)

    # Search common abbreviations
    for alias, full_name in aliases.items():

        pattern = (
            r"(?<!\w)"
            + re.escape(alias.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, normalized_text):

            # Add the full name if it exists in the database
            if full_name in all_skills:
                found_skills.add(full_name)

    return sorted(found_skills, key=str.lower)


def extract_skills_by_role(resume_text, skills_database=None):
    """
    Identify skills relevant to each job role.

    Returns:
        Dictionary containing job roles and matched skills.
    """

    if skills_database is None:
        skills_database = load_skills_database()

    all_found_skills = extract_skills(
        resume_text,
        skills_database
    )

    role_results = {}

    for role, categories in skills_database.items():

        role_skills = get_all_skills({
            role: categories
        })

        matched_skills = [
            skill
            for skill in role_skills
            if skill in all_found_skills
        ]

        if matched_skills:
            role_results[role] = matched_skills

    return role_results