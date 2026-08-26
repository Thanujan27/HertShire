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

owner, repository = parse_github_url(
    github_url
)


# ==========================================
# Notebook to inspect
# ==========================================

file_path = "Chatbot_using_python.ipynb"


print("Repository:")
print(f"{owner}/{repository}")

print("\nNotebook:")
print(file_path)


# ==========================================
# Retrieve notebook
# ==========================================

file_data = get_file_content(
    owner,
    repository,
    file_path
)


if file_data is None:

    print(
        "\nNotebook could not be retrieved."
    )

    exit()


# ==========================================
# Decode Base64
# ==========================================

decoded_bytes = base64.b64decode(
    file_data["content"]
)


decoded_text = decoded_bytes.decode(
    "utf-8"
)


# ==========================================
# Parse JSON
# ==========================================

notebook = json.loads(
    decoded_text
)


# ==========================================
# Get cells
# ==========================================

cells = notebook.get(
    "cells",
    []
)


# ==========================================
# Extract code cells
# ==========================================

code_cells = []

for index, cell in enumerate(
    cells,
    start=1
):

    if cell.get("cell_type") == "code":

        source = cell.get(
            "source",
            []
        )

        code = "".join(source)

        code_cells.append(
            {
                "cell_number": index,
                "code": code
            }
        )


# ==========================================
# Display results
# ==========================================

print(
    "\nCode Cell Count:"
)

print(
    len(code_cells)
)


print(
    "\nCODE CELLS"
)

print(
    "----------"
)


for cell in code_cells:

    print(
        f"\n--- Cell {cell['cell_number']} ---"
    )

    print(
        cell["code"]
    )