from data.test_candidate import candidate

from services.semantic_matching import (
    calculate_semantic_similarity,
    build_github_project_text
)

from services.github_evidence import (
    parse_github_url,
    get_repository,
    get_readme,
    get_repository_contents,
    get_commits,
    analyse_commit_history,
    analyse_contribution,
    get_code_from_repository
)


from services.semantic_matching import (
    calculate_semantic_similarity,
    build_github_project_text
)


from services.technology_evidence import (
    find_technology_evidence
)


from services.evidence_profile import (
    create_evidence_profile
)

# ==========================================
# Candidate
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

github_username = candidate.get(
    "github_username"
)


claimed_technologies = [
    "python",
    "nlp",
    "tf-idf",
    "machine learning"
]


print("Candidate ID:")
print(candidate_id)

print("\nGitHub:")
print(github_url)

print("\nGitHub username:")
print(github_username)


# ==========================================
# Repository
# ==========================================

owner, repository = parse_github_url(
    github_url
)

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

print("\nRepository:")
print(
    f"{owner}/{repository}"
)


# ==========================================
# README
# ==========================================

readme = get_readme(
    owner,
    repository
)


# ==========================================
# Repository contents
# ==========================================

repository_contents = (
    get_repository_contents(
        owner,
        repository
    )
)


# ==========================================
# Code evidence
# ==========================================

code_result = get_code_from_repository(
    owner,
    repository,
    repository_contents
)


code_text = code_result[
    "code"
]

code_files = code_result[
    "files"
]


print(
    "\nFiles inspected:"
)

print(
    len(code_files)
)


# ==========================================
# Semantic similarity
# ==========================================

github_project_text = (
    build_github_project_text(
        repository_description,
        readme
    )
)

if github_project_text:

    semantic_similarity = (
        calculate_semantic_similarity(
            project_description,
            github_project_text
        )
    )

else:

    semantic_similarity = None

# ==========================================
# Technology evidence
# ==========================================

technology_evidence = (
    find_technology_evidence(
        claimed_technologies,
        readme,
        repository_contents,
        code_text,
        code_files
    )
)


# ==========================================
# Commit history
# ==========================================

commits = get_commits(
    owner,
    repository
)


# ==========================================
# Development evidence
# ==========================================

development_evidence = (
    analyse_commit_history(
        commits
    )
)


# ==========================================
# Contribution evidence
# ==========================================

contribution_evidence = (
    analyse_contribution(
        commits,
        github_username
    )
)


# ==========================================
# Create complete profile
# ==========================================

profile = create_evidence_profile(
    candidate_id,
    semantic_similarity,
    technology_evidence,
    development_evidence,
    contribution_evidence
)


# ==========================================
# Display profile
# ==========================================

print("\n")
print("=" * 60)
print("COMPLETE CANDIDATE EVIDENCE PROFILE")
print("=" * 60)


# ==========================================
# Semantic similarity
# ==========================================

print(
    "\nCV ↔ GitHub Project Similarity:"
)

print(
    profile[
        "semantic_project_similarity"
    ]
)


# ==========================================
# Technology evidence
# ==========================================

print(
    "\nTechnology Evidence"
)

print(
    "-------------------"
)


for technology, result in (
    profile[
        "technology_evidence"
    ].items()
):

    print(
        f"\n{technology}"
    )

    print(
        "README:",
        result[
            "readme_match"
        ]
    )

    print(
        "Filename matches:",
        result[
            "filename_matches"
        ]
    )

    print(
        "Code:",
        result[
            "code_match"
        ]
    )

    print(
        "Code matches:",
        result[
            "code_matches"
        ]
    )

    print(
        "Supporting files:"
    )

    for file_data in result[
        "supporting_files"
    ]:

        print(
            "  -",
            file_data[
                "filename"
            ]
        )


# ==========================================
# Development evidence
# ==========================================

development = profile[
    "development_evidence"
]


print(
    "\nDevelopment Evidence"
)

print(
    "--------------------"
)


if development:

    print(
        "First commit:",
        development[
            "first_commit"
        ]
    )

    print(
        "Last commit:",
        development[
            "last_commit"
        ]
    )

    print(
        "Development span:",
        development[
            "development_span_days"
        ],
        "days"
    )

    print(
        "Commit count:",
        development[
            "commit_count"
        ]
    )

    print(
        "Active months:",
        development[
            "active_month_count"
        ]
    )


# ==========================================
# Contribution evidence
# ==========================================

contribution = profile[
    "contribution_evidence"
]


print(
    "\nContribution Evidence"
)

print(
    "---------------------"
)


print(
    "Candidate username:",
    contribution[
        "candidate_username"
    ]
)

print(
    "Candidate commits:",
    contribution[
        "candidate_commit_count"
    ]
)

print(
    "Total commits:",
    contribution[
        "total_commit_count"
    ]
)

print(
    "Contribution percentage:",
    contribution[
        "candidate_commit_percentage"
    ],
    "%"
)

print(
    "Appears to have contributed:",
    contribution[
        "contributing"
    ]
)