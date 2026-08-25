def extract_skill_matches(job_description, resume_text, skills):
    """
    Find required skills and their aliases in a job description
    and resume.
    """

    job_text = job_description.lower()
    resume_text = resume_text.lower()

    skill_aliases = {
        "Python": ["python"],
        "Machine Learning": [
            "machine learning",
            "ml"
        ],
        "NLP": [
            "nlp",
            "natural language processing"
        ],
        "Data Analysis": [
            "data analysis",
            "data analytics",
            "data analyst"
        ],
        "Flask": [
            "flask"
        ],
        "SQL": [
            "sql",
            "structured query language"
        ]
    }

    required_skills = []

    for skill in skills:

        aliases = skill_aliases.get(
            skill,
            [skill.lower()]
        )

        if any(alias in job_text for alias in aliases):
            required_skills.append(skill)

    matched_skills = []

    for skill in required_skills:

        aliases = skill_aliases.get(
            skill,
            [skill.lower()]
        )

        if any(alias in resume_text for alias in aliases):
            matched_skills.append(skill)

    missing_skills = [
        skill
        for skill in required_skills
        if skill not in matched_skills
    ]

    return required_skills, matched_skills, missing_skills


if __name__ == "__main__":

    job_description = """
    Python Developer with experience in machine learning,
    natural language processing, data analysis, Flask and SQL.
    """

    resume = """
    Software Developer with experience in Python, SQL,
    Node.js and REST API development.
    """

    skills = [
        "Python",
        "Machine Learning",
        "NLP",
        "Data Analysis",
        "Flask",
        "SQL"
    ]

    required_skills, matched_skills, missing_skills = (
        extract_skill_matches(
            job_description,
            resume,
            skills
        )
    )

    print("REQUIRED SKILLS:")
    print(required_skills)

    print("\nMATCHED SKILLS:")
    print(matched_skills)

    print("\nMISSING SKILLS:")
    print(missing_skills)