from services.github_evidence import (
    parse_github_url,
    get_repository,
    get_readme,
    get_languages,
    get_repository_contents,
    get_commits,
    analyse_commit_history
)

from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_repository,
    get_readme,
    get_languages,
    get_repository_contents,
    get_commits,
    analyse_commit_history
)


print("Candidate ID:", candidate["candidate_id"])

print(
    "Project:",
    candidate["project_description"]
)

print(
    "GitHub:",
    candidate["github_url"]
)


github_url = candidate["github_url"]


owner, repository = parse_github_url(
    github_url
)

print("\nOwner:", owner)
print("Repository:", repository)
# ==================================================
# GitHub repository to test
# ==================================================

github_url = (
    "https://github.com/"
    "dr-mushtaq/"
    "natural-language-processing-projects-python"
)


# ==================================================
# 1. Parse GitHub URL
# ==================================================

owner, repository = parse_github_url(
    github_url
)

print("Owner:", owner)
print("Repository:", repository)


# ==================================================
# 2. Get repository information
# ==================================================

repo = get_repository(
    owner,
    repository
)


if repo:

    print("\nRepository")
    print("----------")

    print(
        "Name:",
        repo["full_name"]
    )

    print(
        "Description:",
        repo["description"]
    )

    print(
        "Created:",
        repo["created_at"]
    )

    print(
        "Updated:",
        repo["updated_at"]
    )

    print(
        "Language:",
        repo["language"]
    )

else:

    print("Repository could not be retrieved.")


# ==================================================
# 3. Get README
# ==================================================

readme = get_readme(
    owner,
    repository
)


print("\nREADME")
print("------")


if readme:

    # Only display the first 500 characters
    # so the terminal doesn't become too large.

    print(
        readme[:500]
    )

else:

    print(
        "No README available."
    )


# ==================================================
# 4. Get programming languages
# ==================================================

languages = get_languages(
    owner,
    repository
)


print("\nRepository Languages")
print("--------------------")


if languages:

    for language, bytes_count in languages.items():

        print(
            language,
            ":",
            bytes_count
        )

else:

    print(
        "No language information available."
    )


# ==================================================
# 5. Get repository files
# ==================================================

contents = get_repository_contents(
    owner,
    repository
)


print("\nRepository Files")
print("----------------")


if contents:

    for item in contents:

        print(
            item["name"],
            "|",
            item["type"]
        )

else:

    print(
        "No repository contents available."
    )


# ==================================================
# 6. Get commit history
# ==================================================

commits = get_commits(
    owner,
    repository
)


# ==================================================
# 7. Analyse commit history
# ==================================================

analysis = analyse_commit_history(
    commits
)


print("\nDevelopment Evidence")
print("--------------------")


if analysis:

    print(
        "First commit:",
        analysis["first_commit"]
    )

    print(
        "Last commit:",
        analysis["last_commit"]
    )

    print(
        "Development span:",
        analysis["development_span_days"],
        "days"
    )

    print(
        "Commit count:",
        analysis["commit_count"]
    )

    print(
        "Active months:",
        analysis["active_month_count"]
    )

else:

    print(
        "No commit history available."
    )