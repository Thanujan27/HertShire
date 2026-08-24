def extract_skill_matches(job_description, resume_text, skills):
    """
    Find which predefined skills occur in the job description
    and resume.
    """

    job_text = job_description.lower()
    resume_text = resume_text.lower()

    required_skills = [
        skill
        for skill in skills
        if skill.lower() in job_text
    ]

    matched_skills = [
        skill
        for skill in required_skills
        if skill.lower() in resume_text
    ]

    missing_skills = [
        skill
        for skill in required_skills
        if skill.lower() not in resume_text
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

    required_skills, matched_skills, missing_skills = extract_skill_matches(
        job_description,
        resume,
        skills
    )

    print("REQUIRED SKILLS:")
    print(required_skills)

    print("\nMATCHED SKILLS:")
    print(matched_skills)

    print("\nMISSING SKILLS:")
    print(missing_skills)