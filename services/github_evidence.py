import os
import requests
import base64
import json

from datetime import datetime

from dotenv import load_dotenv

load_dotenv()


GITHUB_TOKEN = os.getenv(
    "GITHUB_TOKEN"
)


HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10"
}


if GITHUB_TOKEN:

    HEADERS["Authorization"] = (
        f"Bearer {GITHUB_TOKEN}"
    )

def parse_github_url(github_url):
    """Extract owner and repository from GitHub URL."""

    github_url = github_url.rstrip("/")

    parts = github_url.split("/")

    owner = parts[-2]
    repository = parts[-1]

    return owner, repository


def get_repository(owner, repository):
    """Get basic repository information."""

    url = f"https://api.github.com/repos/{owner}/{repository}"

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code != 200:

        print("Repository API error:", response.status_code)
        print("GitHub message:", response.text)

        return None

    return response.json()


def get_readme(owner, repository):
    """Get and decode repository README text."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/readme"
    )

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code != 200:
        print(
            f"README API error: "
            f"{response.status_code}"
        )

        try:
            print(
                "GitHub message:",
                response.json().get("message")
            )
        except Exception:
            pass

        return None

    data = response.json()

    content = data.get("content")

    if not content:
        return None

    try:
        decoded_content = base64.b64decode(
            content
        ).decode(
            "utf-8",
            errors="replace"
        )

        return decoded_content

    except Exception as error:

        print(
            "README decoding error:",
            error
        )

        return None


def get_languages(owner, repository):
    """Get programming languages detected by GitHub."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/languages"
    )

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code != 200:

        print("Language API error:", response.status_code)
        print("GitHub message:", response.text)

        return {}

    return response.json()


def get_repository_contents(owner, repository):
    """Get files and folders from repository root."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/contents"
    )

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code != 200:

        print("Contents API error:", response.status_code)
        print("GitHub message:", response.text)

        return []

    return response.json()

def get_repository(owner, repository):
    """Get repository information."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}"
    )

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code != 200:
        print(
            f"Repository API error: "
            f"{response.status_code}"
        )

        try:
            print(
                "GitHub message:",
                response.json().get("message")
            )
        except Exception:
            pass

        return None

    return response.json()

def get_file_content(owner, repository, file_name):
    """Get and decode a file from GitHub."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/contents/"
        f"{file_name}"
    )

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=30
        )

    except requests.exceptions.RequestException as error:

        print(
            f"File request failed: "
            f"{file_name}"
        )

        print(
            f"Error: {error}"
        )

        return None

    if response.status_code != 200:

        print(
            f"File API error: "
            f"{response.status_code}"
        )

        try:

            print(
                "GitHub message:",
                response.json().get(
                    "message"
                )
            )

        except Exception:

            pass

        return None

    data = response.json()

    content = data.get(
        "content"
    )

    if not content:

        return None

    try:

        decoded_content = (
            base64.b64decode(
                content
            )
            .decode(
                "utf-8",
                errors="replace"
            )
        )

        return decoded_content

    except Exception as error:

        print(
            f"File decoding error: "
            f"{file_name}"
        )

        print(
            f"Error: {error}"
        )

        return None



def get_code_from_repository(
    owner,
    repository,
    repository_contents
):
    """
    Retrieve code from Python and Jupyter Notebook
    files and keep track of inspected files.
    """

    all_code = []
    inspected_files = []

    for item in repository_contents:

        file_name = item.get(
            "name",
            ""
        )

        file_type = item.get(
            "type",
            ""
        )

        lower_name = file_name.lower()

        if not (
            lower_name.endswith(".py")
            or lower_name.endswith(".ipynb")
        ):
            continue

        if file_type != "file":
            continue

        print(
            f"Inspecting: {file_name}"
        )

        file_data = get_file_content(
            owner,
            repository,
            file_name
        )

        if not file_data:
            continue

        try:

            # get_file_content() already
            # returns decoded text
            decoded_text = file_data

            file_code = ""

            # --------------------------------
            # Jupyter Notebook
            # --------------------------------

            if lower_name.endswith(".ipynb"):

                notebook = json.loads(
                    decoded_text
                )

                cells = notebook.get(
                    "cells",
                    []
                )

                for cell in cells:

                    if cell.get(
                        "cell_type"
                    ) == "code":

                        source = cell.get(
                            "source",
                            []
                        )

                        file_code += "".join(
                            source
                        )

            # --------------------------------
            # Python file
            # --------------------------------

            else:

                file_code = decoded_text

            # --------------------------------
            # Store extracted code
            # --------------------------------

            if file_code:

                all_code.append(
                    file_code
                )

                inspected_files.append(
                    {
                        "filename": file_name,
                        "code": file_code
                    }
                )

        except Exception as error:

            print(
                f"Could not process "
                f"{file_name}: {error}"
            )

    # --------------------------------
    # Combine all code
    # --------------------------------

    combined_code = "\n".join(
        all_code
    )

    return {
        "code": combined_code,
        "files": inspected_files
    }


def get_commits(owner, repository):
    """Get complete accessible commit history."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/commits"
    )

    all_commits = []

    page = 1

    while True:

        response = requests.get(
            url,
            headers=HEADERS,
            params={
                "per_page": 100,
                "page": page
            }
        )

        if response.status_code != 200:

            print("Commit API error:", response.status_code)
            print("GitHub message:", response.text)

            break

        commits = response.json()

        if not commits:
            break

        all_commits.extend(commits)

        print(
            f"Retrieved page {page}: "
            f"{len(commits)} commits"
        )

        if len(commits) < 100:
            break

        page += 1

    return all_commits


def analyse_commit_history(commits):
    """Analyse GitHub commit history."""

    if not commits:
        return None

    commit_dates = []

    for commit in commits:

        date_string = commit["commit"]["author"]["date"]

        date = datetime.fromisoformat(
            date_string.replace("Z", "+00:00")
        )

        commit_dates.append(date)

    first_commit = min(commit_dates)

    last_commit = max(commit_dates)

    development_span = (
        last_commit - first_commit
    ).days

    commit_count = len(commit_dates)

    active_months = set()

    for date in commit_dates:

        month = date.strftime("%Y-%m")

        active_months.add(month)

    return {
        "first_commit": first_commit,
        "last_commit": last_commit,
        "development_span_days": development_span,
        "commit_count": commit_count,
        "active_months": sorted(active_months),
        "active_month_count": len(active_months)
    }

def analyse_contribution(
    commits,
    candidate_github_username
):
    """
    Analyse whether the candidate's GitHub username
    appears among repository commit authors.

    This provides contribution evidence only.
    It does not prove ownership or authenticity.
    """

    if not commits:
        return {
            "candidate_username": candidate_github_username,
            "candidate_commit_count": 0,
            "candidate_commit_percentage": 0.0,
            "contributing": False,
            "authors": []
        }

    candidate_username = (
        candidate_github_username
        .lower()
        if candidate_github_username
        else ""
    )

    total_commits = len(commits)

    candidate_commits = 0

    authors = []

    for commit in commits:

        author = commit.get(
            "author"
        )

        if not author:
            continue

        login = author.get(
            "login"
        )

        name = author.get(
            "name"
        )

        if login:

            authors.append(
                login
            )

            if (
                login.lower()
                == candidate_username
            ):
                candidate_commits += 1

    authors = list(
        dict.fromkeys(
            authors
        )
    )

    percentage = (
        candidate_commits
        / total_commits
        * 100
        if total_commits > 0
        else 0.0
    )

    return {
        "candidate_username":
            candidate_github_username,

        "candidate_commit_count":
            candidate_commits,

        "total_commit_count":
            total_commits,

        "candidate_commit_percentage":
            round(
                percentage,
                2
            ),

        "contributing":
            candidate_commits > 0,

        "authors":
            authors
    }