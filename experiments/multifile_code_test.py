from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_repository_contents,
    get_code_from_repository
)


# ==========================================
# Candidate
# ==========================================

github_url = candidate["github_url"]


# ==========================================
# Repository
# ==========================================

owner, repository = parse_github_url(
    github_url
)

print("Repository:")
print(
    f"{owner}/{repository}"
)


# ==========================================
# Get repository files
# ==========================================

repository_contents = (
    get_repository_contents(
        owner,
        repository
    )
)


# ==========================================
# Inspect code files
# ==========================================

result = get_code_from_repository(
    owner,
    repository,
    repository_contents
)


# ==========================================
# Display results
# ==========================================

print(
    "\nMULTI-FILE CODE ANALYSIS"
)

print(
    "------------------------"
)


print(
    "\nFiles inspected:"
)


for file_name in result[
    "inspected_files"
]:

    print(
        file_name
    )


print(
    "\nTotal files inspected:"
)

print(
    len(
        result["inspected_files"]
    )
)


print(
    "\nCombined code characters:"
)

print(
    len(
        result["code"]
    )
)