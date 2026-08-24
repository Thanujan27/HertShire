from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


job_description = "Python developer with machine learning experience"

resumes = [
    "Python developer with machine learning experience",
    "Java developer with Spring Boot experience",
    "Python machine learning NLP data scientist"
]


# Combine the job description and resumes
documents = [job_description] + resumes


# Create TF-IDF representation using unigrams and bigrams
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

matrix = vectorizer.fit_transform(documents)


print("Features:")
print(vectorizer.get_feature_names_out())


print("\nTF-IDF Matrix:")
print(matrix.toarray())


# Calculate similarity between the job and each resume
similarities = cosine_similarity(
    matrix[0:1],
    matrix[1:]
)


print("\nCosine Similarity Scores:")

for i, score in enumerate(similarities[0], start=1):
    print(f"Resume {i}: {score:.4f}")