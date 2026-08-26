import base64
import json

from data.test_candidate import candidate

from services.github_evidence import (
    parse_github_url,
    get_file_content
)


# ==========================================
# Candidate GitHub repository
# ==========================================

github_url = candidate["github_url"]


# ==========================================
# Parse GitHub URL
# ==========================================

owner, repository = parse_github_url(
    github_url
)


# ==========================================
# Notebook to inspect
# ==========================================

file_path = "Chatbot_using_python.ipynb"


print("Repository:")
print(f"{owner}/{repository}")

print("\nFile:")
print(file_path)


# ==========================================
# Get file from GitHub
# ==========================================

file_data = get_file_content(
    owner,
    repository,
    file_path
)


if file_data is None:

    print(
        "\nFile could not be retrieved."
    )

else:

    print(
        "\nEncoding:",
        file_data["encoding"]
    )


    # ======================================
    # Decode Base64
    # ======================================

    decoded_bytes = base64.b64decode(
        file_data["content"]
    )


    decoded_text = decoded_bytes.decode(
        "utf-8"
    )


    print(
        "\nDecoded content preview:"
    )

    print(
        decoded_text[:500]
    )


    # ======================================
    # Parse notebook JSON
    # ======================================

    notebook = json.loads(
        decoded_text
    )


    print(
        "\nNotebook successfully parsed."
    )


    # ======================================
    # Count cells
    # ======================================

    cells = notebook.get(
        "cells",
        []
    )


    print(
        "Number of cells:",
        len(cells)
    )


    # ======================================
    # Display cell types
    # ======================================

    print(
        "\nNotebook Cells"
    )

    print(
        "--------------"
    )


    for index, cell in enumerate(
        cells,
        start=1
    ):

        cell_type = cell.get(
            "cell_type"
        )

        print(
            f"Cell {index}: {cell_type}"
        )