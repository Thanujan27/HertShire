import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from services.skill_matching import extract_skill_matches


# --------------------------------------------------
# 1. Load cleaned dataset
# --------------------------------------------------

df = pd.read_csv("data/cleaned_resumes.csv")

df["Resume_str"] = df["Resume_str"].fillna("")


# --------------------------------------------------
# 2. Job description
# --------------------------------------------------

job_description = """
Python Developer with experience in machine learning,
natural language processing, data analysis, Flask and SQL.
"""


# --------------------------------------------------
# 3. Required skills
# --------------------------------------------------

skills = [
    "Python",
    "Machine Learning",
    "NLP",
    "Data Analysis",
    "Flask",
    "SQL"
]


# --------------------------------------------------
# 4. TF-IDF
# --------------------------------------------------

documents = [job_description] + df["Resume_str"].tolist()

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

matrix = vectorizer.fit_transform(documents)

job_vector = matrix[0:1]
resume_vectors = matrix[1:]

similarities = cosine_similarity(
    job_vector,
    resume_vectors
)[0]

df["tfidf_score"] = similarities


# --------------------------------------------------
# 5. Skill matching
# --------------------------------------------------

skill_match_counts = []
skill_match_percentages = []

for resume in df["Resume_str"]:

    required_skills, matched_skills, missing_skills = (
        extract_skill_matches(
            job_description,
            resume,
            skills
        )
    )

    matched_count = len(matched_skills)
    required_count = len(required_skills)

    if required_count > 0:
        percentage = matched_count / required_count
    else:
        percentage = 0

    skill_match_counts.append(matched_count)
    skill_match_percentages.append(percentage)


df["matched_skills"] = skill_match_counts
df["skill_match_percentage"] = skill_match_percentages


# --------------------------------------------------
# 6. TF-IDF ranking
# --------------------------------------------------

tfidf_ranking = df.sort_values(
    by="tfidf_score",
    ascending=False
)


print("\nTOP 10 BY TF-IDF")
print("=" * 80)

for rank, (_, row) in enumerate(
    tfidf_ranking.head(10).iterrows(),
    start=1
):

    print(
        f"{rank}. "
        f"ID: {row['ID']} | "
        f"Category: {row['Category']} | "
        f"TF-IDF: {row['tfidf_score']:.4f} | "
        f"Skills: {row['matched_skills']}/{len(skills)}"
    )


# --------------------------------------------------
# 7. Skill ranking
# --------------------------------------------------

skill_ranking = df.sort_values(
    by=["matched_skills", "tfidf_score"],
    ascending=[False, False]
)


print("\nTOP 10 BY SKILL MATCH")
print("=" * 80)

for rank, (_, row) in enumerate(
    skill_ranking.head(10).iterrows(),
    start=1
):

    print(
        f"{rank}. "
        f"ID: {row['ID']} | "
        f"Category: {row['Category']} | "
        f"Skills: {row['matched_skills']}/{len(skills)} | "
        f"TF-IDF: {row['tfidf_score']:.4f}"
    )