from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_commits,
    analyse_contribution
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

github_username = candidate.get(
    "github_username"
)


print("Candidate ID:")
print(candidate_id)

print(
    "\nCandidate GitHub username:"
)

print(
    github_username
)


# ==========================================
# Repository
# ==========================================

owner, repository = parse_github_url(
    github_url
)

print(
    "\nRepository:"
)

print(
    f"{owner}/{repository}"
)


# ==========================================
# Get commits
# ==========================================

commits = get_commits(
    owner,
    repository
)


print(
    "\nTotal commits retrieved:"
)

print(
    len(commits)
)


# ==========================================
# Analyse contribution
# ==========================================

result = analyse_contribution(
    commits,
    github_username
)


# ==========================================
# Display
# ==========================================

print(
    "\nCONTRIBUTION EVIDENCE"
)

print(
    "---------------------"
)

print(
    "Candidate username:",
    result[
        "candidate_username"
    ]
)

print(
    "Candidate commits:",
    result[
        "candidate_commit_count"
    ]
)

print(
    "Total commits:",
    result[
        "total_commit_count"
    ]
)

print(
    "Candidate contribution:",
    result[
        "candidate_commit_percentage"
    ],
    "%"
)

print(
    "Appears to have contributed:",
    result[
        "contributing"
    ]
)

print(
    "\nCommit authors:"
)

for author in result[
    "authors"
]:

    print(
        "-",
        author
    )