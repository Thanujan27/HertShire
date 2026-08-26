from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# CV project description
cv_project = """
Developed an NLP-based resume screening system using Python,
TF-IDF and machine learning to rank candidates.
"""


# GitHub project description
github_project = """
A Python recruitment application that uses natural language
processing, TF-IDF and machine learning techniques to rank
and screen candidate resumes.
"""


# Load Sentence-BERT model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Convert both descriptions into embeddings
cv_embedding = model.encode([cv_project])
github_embedding = model.encode([github_project])


# Calculate semantic similarity
similarity = cosine_similarity(
    cv_embedding,
    github_embedding
)[0][0]


print("CV ↔ GitHub Project Similarity:")
print(f"{similarity:.4f}")

# Get repository README
readme_url = "https://api.github.com/repos/octocat/Hello-World/readme"

readme_response = requests.get(
    readme_url,
    headers={
        "Accept": "application/vnd.github.raw+json"
    }
)

print("\nREADME API status:", readme_response.status_code)

if readme_response.status_code == 200:
    readme_text = readme_response.text

    print("\nREADME:")
    print(readme_text[:1000])

else:
    print("README could not be retrieved.")