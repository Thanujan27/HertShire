import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load cleaned resume dataset
df = pd.read_csv("data/cleaned_resumes.csv")


# Remove any missing resume text
df["Resume_str"] = df["Resume_str"].fillna("")


# Sample job description
job_description = """
Python Developer with experience in machine learning,
natural language processing, data analysis, Flask and SQL.
"""


# Resume texts
resumes = df["Resume_str"].tolist()


# Create TF-IDF representation
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)


# Fit TF-IDF on resumes and job description
documents = [job_description] + resumes

matrix = vectorizer.fit_transform(documents)


# Job vector
job_vector = matrix[0:1]


# Resume vectors
resume_vectors = matrix[1:]


# Calculate cosine similarity
similarities = cosine_similarity(
    job_vector,
    resume_vectors
)[0]


# Add similarity scores to dataframe
df["similarity_score"] = similarities


# Sort highest similarity first
ranked_resumes = df.sort_values(
    by="similarity_score",
    ascending=False
)


# Display top 10 candidates
print("\nTOP 10 RESUME MATCHES:")
print("=" * 80)

for rank, (_, row) in enumerate(
    ranked_resumes.head(10).iterrows(),
    start=1
):

    print(
        f"\n{rank}. "
        f"ID: {row['ID']} | "
        f"Category: {row['Category']} | "
        f"Score: {row['similarity_score']:.4f}"
    )

    print("Resume preview:")
    print(row["Resume_str"][:500])
    print(
        f"{rank}. "
        f"ID: {row['ID']} | "
        f"Category: {row['Category']} | "
        f"Score: {row['similarity_score']:.4f}"
    )