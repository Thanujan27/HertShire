from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_repository,
    get_readme
)

from services.semantic_matching import (
    calculate_semantic_similarity,
    build_github_project_text
)


# ==========================================
# Candidate information
# ==========================================

candidate_id = candidate[
    "candidate_id"
]

project_description = candidate[
    "project_description"
]

github_url = candidate[
    "github_url"
]


print("Candidate ID:")
print(candidate_id)

print("\nCV Project:")
print(project_description)


# ==========================================
# Parse GitHub URL
# ==========================================

owner, repository = parse_github_url(
    github_url
)


print("\nGitHub Repository:")
print(
    f"{owner}/{repository}"
)


# ==========================================
# Get repository information
# ==========================================

repository_info = get_repository(
    owner,
    repository
)


repository_description = ""

if repository_info:

    repository_description = (
        repository_info.get(
            "description",
            ""
        )
        or ""
    )


print("\nRepository Description:")
print(repository_description)


# ==========================================
# Get README
# ==========================================

readme = get_readme(
    owner,
    repository
)


if readme is None:

    print(
        "\nREADME could not be retrieved."
    )

else:

    print("\nGitHub README:")
    print(
        readme[:500]
    )


# ==========================================
# Build GitHub project text
# ==========================================

github_project_text = (
    build_github_project_text(
        repository_description,
        readme
    )
)


# ==========================================
# Semantic similarity
# ==========================================

if github_project_text:

    similarity = (
        calculate_semantic_similarity(
            project_description,
            github_project_text
        )
    )

else:

    similarity = None


# ==========================================
# Display result
# ==========================================

print(
    "\nCV ↔ GitHub Semantic Similarity:"
)


if similarity is not None:

    print(
        f"{similarity:.4f}"
    )

else:

    print(
        "Could not calculate similarity."
    )