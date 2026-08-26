from data.test_candidate import candidates

from services.github_evidence import (
    parse_github_url,
    get_repository,
    get_readme,
    get_repository_contents,
    get_code_from_repository,
    get_commits,
    analyse_commit_history,
    analyse_contribution
)

from services.semantic_matching import (
    calculate_semantic_similarity,
    build_github_project_text
)

from services.technology_evidence import (
    find_technology_evidence
)


# ============================================================
# Store results for all candidates
# ============================================================

results = []


# ============================================================
# Process candidates
# ============================================================

for candidate in candidates:

    print("\n")
    print("=" * 70)
    print("CANDIDATE")
    print("=" * 70)

    # --------------------------------------------------------
    # Candidate information
    # --------------------------------------------------------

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

    claimed_technologies = candidate[
        "technologies"
    ]

    print(
        "Candidate ID:",
        candidate_id
    )

    print(
        "GitHub:",
        github_url
    )

    print(
        "GitHub username:",
        github_username
    )


    # ========================================================
    # Repository
    # ========================================================

    owner, repository = parse_github_url(
        github_url
    )

    print(
        "Repository:",
        f"{owner}/{repository}"
    )


    # ========================================================
    # Repository information
    # ========================================================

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


    # ========================================================
    # README
    # ========================================================

    readme = get_readme(
        owner,
        repository
    )


    # ========================================================
    # Build GitHub project text
    # ========================================================

    github_project_text = (
        build_github_project_text(
            repository_description,
            readme
        )
    )


    # ========================================================
    # Semantic similarity
    # ========================================================

    if github_project_text:

        semantic_similarity = (
            calculate_semantic_similarity(
                project_description,
                github_project_text
            )
        )

    else:

        semantic_similarity = None


    # ========================================================
    # Repository contents
    # ========================================================

    repository_contents = (
        get_repository_contents(
            owner,
            repository
        )
    )


    # ========================================================
    # Code evidence
    # ========================================================

    code_result = (
        get_code_from_repository(
            owner,
            repository,
            repository_contents
        )
    )

    code_text = code_result[
        "code"
    ]

    code_files = code_result[
        "files"
    ]


    # ========================================================
    # Technology evidence
    # ========================================================

    technology_evidence = (
        find_technology_evidence(
            claimed_technologies,
            readme,
            repository_contents,
            code_text,
            code_files
        )
    )


    # ========================================================
    # Commit history
    # ========================================================

    commits = get_commits(
        owner,
        repository
    )


    # ========================================================
    # Development evidence
    # ========================================================

    development_evidence = (
        analyse_commit_history(
            commits
        )
    )


    # ========================================================
    # Contribution evidence
    # ========================================================

    contribution_evidence = (
        analyse_contribution(
            commits,
            github_username
        )
    )


    # ========================================================
    # Create structured candidate result
    # ========================================================

    candidate_result = {

        "candidate_id":
            candidate_id,

        "github_url":
            github_url,

        "github_username":
            github_username,

        "repository":
            f"{owner}/{repository}",

        "semantic_similarity":
            semantic_similarity,

        "technology_evidence":
            technology_evidence,

        "development_evidence":
            development_evidence,

        "contribution_evidence":
            contribution_evidence
    }


    # ========================================================
    # Store result
    # ========================================================

    results.append(
        candidate_result
    )


    # ========================================================
    # Display current candidate
    # ========================================================

    print(
        "\nSEMANTIC SIMILARITY"
    )

    print(
        semantic_similarity
    )


    # ========================================================
    # Technology evidence
    # ========================================================

    print(
        "\nTECHNOLOGY EVIDENCE"
    )

    for technology, evidence in (
        technology_evidence.items()
    ):

        print(
            technology,
            "→",
            "README:",
            evidence[
                "readme_match"
            ],
            "| Code:",
            evidence[
                "code_match"
            ]
        )


    # ========================================================
    # Development evidence
    # ========================================================

    print(
        "\nDEVELOPMENT EVIDENCE"
    )

    if development_evidence:

        print(
            "Commits:",
            development_evidence[
                "commit_count"
            ]
        )

        print(
            "Development span:",
            development_evidence[
                "development_span_days"
            ],
            "days"
        )

        print(
            "Active months:",
            development_evidence[
                "active_month_count"
            ]
        )

    else:

        print(
            "No development evidence"
        )


    # ========================================================
    # Contribution evidence
    # ========================================================

    print(
        "\nCONTRIBUTION EVIDENCE"
    )

    print(
        "Candidate commits:",
        contribution_evidence[
            "candidate_commit_count"
        ]
    )

    print(
        "Total commits:",
        contribution_evidence[
            "total_commit_count"
        ]
    )

    print(
        "Contribution:",
        contribution_evidence[
            "candidate_commit_percentage"
        ],
        "%"
    )

    print(
        "Contributed:",
        contribution_evidence[
            "contributing"
        ]
    )


# ============================================================
# Structured results summary
# ============================================================

print("\n")
print("=" * 70)
print("STRUCTURED RESULTS")
print("=" * 70)


for result in results:

    print(
        "\nCandidate:",
        result[
            "candidate_id"
        ]
    )

    print(
        "Repository:",
        result[
            "repository"
        ]
    )

    print(
        "Semantic similarity:",
        result[
            "semantic_similarity"
        ]
    )


    # --------------------------------------------------------
    # Technology summary
    # --------------------------------------------------------

    technology_evidence = result[
        "technology_evidence"
    ]

    print(
        "Technology evidence:"
    )

    for technology, evidence in (
        technology_evidence.items()
    ):

        print(
            " ",
            technology,
            "→",
            "README:",
            evidence[
                "readme_match"
            ],
            "| Code:",
            evidence[
                "code_match"
            ]
        )


    # --------------------------------------------------------
    # Development summary
    # --------------------------------------------------------

    development = result[
        "development_evidence"
    ]

    if development:

        print(
            "Commits:",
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


    # --------------------------------------------------------
    # Contribution summary
    # --------------------------------------------------------

    contribution = result[
        "contribution_evidence"
    ]

    print(
        "Candidate commits:",
        contribution[
            "candidate_commit_count"
        ]
    )

    print(
        "Contribution:",
        contribution[
            "candidate_commit_percentage"
        ],
        "%"
    )

    print(
        "Contributed:",
        contribution[
            "contributing"
        ]
    )


# ============================================================
# Final count
# ============================================================

print("\n")
print("=" * 70)
print("TOTAL CANDIDATES PROCESSED")
print("=" * 70)

print(
    len(results)
)