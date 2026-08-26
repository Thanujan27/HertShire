from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_readme,
    get_repository_contents,
    get_code_from_repository
)

from services.technology_evidence import (
    find_technology_evidence
)


# ==========================================
# Candidate
# ==========================================

candidate_id = candidate[
    "candidate_id"
]

github_url = candidate[
    "github_url"
]


print("Candidate ID:")
print(candidate_id)

print("\nGitHub:")
print(github_url)


# ==========================================
# Repository
# ==========================================

owner, repository = parse_github_url(
    github_url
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
# Inspect all code files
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
# Claimed technologies
# ==========================================

claimed_technologies = [
    "python",
    "nlp",
    "tf-idf",
    "machine learning"
]


# ==========================================
# Technology evidence
# ==========================================

evidence = find_technology_evidence(
    claimed_technologies,
    readme,
    repository_contents,
    code_text,
    code_files
)


# ==========================================
# Display results
# ==========================================

print(
    "\nTECHNOLOGY EVIDENCE"
)

print(
    "-------------------"
)


for technology, result in evidence.items():

    print(
        "\nTechnology:",
        technology
    )

    print(
        "README match:",
        result[
            "readme_match"
        ]
    )

    print(
        "README matches:",
        result[
            "readme_matches"
        ]
    )

    print(
        "Filename matches:",
        result[
            "filename_matches"
        ]
    )

    print(
        "Code match:",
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
            ],
            "→",
            file_data[
                "matched_aliases"
            ]
        )