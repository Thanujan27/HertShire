import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from services.skill_matching import extract_skill_matches


# --------------------------------------------------
# 1. Load dataset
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
# 4. TF-IDF representation
# --------------------------------------------------

documents = [job_description] + df["Resume_str"].tolist()

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

matrix = vectorizer.fit_transform(documents)

job_vector = matrix[0:1]
resume_vectors = matrix[1:]


# --------------------------------------------------
# 5. TF-IDF similarity
# --------------------------------------------------

df["tfidf_score"] = cosine_similarity(
    job_vector,
    resume_vectors
)[0]


# --------------------------------------------------
# 6. Skill matching
# --------------------------------------------------

matched_counts = []

for resume in df["Resume_str"]:

    required_skills, matched_skills, missing_skills = (
        extract_skill_matches(
            job_description,
            resume,
            skills
        )
    )

    matched_counts.append(len(matched_skills))


df["matched_skills"] = matched_counts


# Skill score between 0 and 1
df["skill_score"] = (
    df["matched_skills"] / len(skills)
)


# --------------------------------------------------
# 7. Test different weighting configurations
# --------------------------------------------------

models = {
    "TF-IDF Only": 1.00,
    "75% TF-IDF + 25% Skills": 0.75,
    "50% TF-IDF + 50% Skills": 0.50,
    "25% TF-IDF + 75% Skills": 0.25,
    "Skills Only": 0.00
}


for model_name, tfidf_weight in models.items():

    skill_weight = 1 - tfidf_weight

    df["final_score"] = (
        tfidf_weight * df["tfidf_score"]
        +
        skill_weight * df["skill_score"]
    )

    ranked = df.sort_values(
        by="final_score",
        ascending=False
    )

    print("\n")
    print("=" * 80)
    print(model_name)
    print("=" * 80)

    for rank, (_, row) in enumerate(
        ranked.head(10).iterrows(),
        start=1
    ):

        print(
            f"{rank}. "
            f"ID: {row['ID']} | "
            f"Category: {row['Category']} | "
            f"Final: {row['final_score']:.4f} | "
            f"TF-IDF: {row['tfidf_score']:.4f} | "
            f"Skills: {row['matched_skills']}/{len(skills)}"
        )