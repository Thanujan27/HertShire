from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def calculate_semantic_similarity(
    cv_project,
    github_project
):
    """
    Calculate semantic similarity between
    a CV project description and GitHub project text.
    """

    embeddings = model.encode(
        [
            cv_project,
            github_project
        ]
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(similarity)


def build_github_project_text(
    repository_description,
    readme
):
    """
    Build the text representation of a GitHub project
    used for CV ↔ GitHub semantic similarity.
    """

    parts = []

    if repository_description:
        parts.append(
            repository_description
        )

    if readme:
        parts.append(
            readme
        )

    return "\n".join(parts)