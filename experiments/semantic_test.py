import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------------
# 1. Load dataset
# -----------------------------------

df = pd.read_csv("data/sample_resumes.csv")


# -----------------------------------
# 2. Load job description
# -----------------------------------

with open("data/sample_job.txt", "r") as file:
    job_description = file.read()


# -----------------------------------
# 3. Load pre-trained semantic model
# -----------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")


# -----------------------------------
# 4. Create resume list
# -----------------------------------

resumes = df["resume_text"].tolist()


# -----------------------------------
# 5. Convert job and resumes to embeddings
# -----------------------------------

job_embedding = model.encode(
    [job_description]
)

resume_embeddings = model.encode(
    resumes
)


# -----------------------------------
# 6. Calculate semantic similarity
# -----------------------------------

similarity_scores = cosine_similarity(
    job_embedding,
    resume_embeddings
)[0]


# -----------------------------------
# 7. Create results table
# -----------------------------------

results = pd.DataFrame({
    "candidate_id": df["id"],
    "category": df["category"],
    "semantic_score": similarity_scores
})


# -----------------------------------
# 8. Sort candidates
# -----------------------------------

results = results.sort_values(
    by="semantic_score",
    ascending=False
)


# -----------------------------------
# 9. Add ranking
# -----------------------------------

results["rank"] = range(
    1,
    len(results) + 1
)


# -----------------------------------
# 10. Display results
# -----------------------------------

print("\nSEMANTIC NLP CANDIDATE RANKING")

print(
    results[
        [
            "rank",
            "candidate_id",
            "category",
            "semantic_score"
        ]
    ].to_string(index=False)
)