from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_file_content
)


# GitHub URL
github_url = candidate["github_url"]


# Parse URL
owner, repository = parse_github_url(
    github_url
)


# File we want to inspect
file_path = "Chatbot_using_python.ipynb"


print("Repository:")
print(f"{owner}/{repository}")

print("\nFile:")
print(file_path)


# Retrieve file
file_data = get_file_content(
    owner,
    repository,
    file_path
)


if file_data:

    print("\nFile information")
    print("-----------------")

    print(
        "Name:",
        file_data["name"]
    )

    print(
        "Path:",
        file_data["path"]
    )

    print(
        "Size:",
        file_data["size"]
    )

    print(
        "Encoding:",
        file_data["encoding"]
    )

    print(
        "Download URL:",
        file_data["download_url"]
    )

    print("\nContent field:")
    print(
        file_data["content"][:500]
    )

else:

    print(
        "File could not be retrieved."
    )