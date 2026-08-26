from services.technology_evidence import (
    find_technology_evidence
)


# Technologies claimed by the candidate
claimed_technologies = [
    "python",
    "nlp",
    "tf-idf",
    "machine learning"
]


# Small test README
readme = """
This project uses Python for Natural Language Processing.
It includes machine learning and TF-IDF techniques.
"""


# Small test repository file list
repository_contents = [
    {
        "name": "NLP_Project.ipynb",
        "type": "file"
    },
    {
        "name": "machine_learning_model.py",
        "type": "file"
    },
    {
        "name": "README.md",
        "type": "file"
    }
]


# Run technology evidence analysis
evidence = find_technology_evidence(
    claimed_technologies,
    readme,
    repository_contents
)


# Display results
print("\nTECHNOLOGY EVIDENCE")
print("-------------------")


for technology, result in evidence.items():

    print(
        "\nTechnology:",
        technology
    )

    print(
        "README match:",
        result["readme_match"]
    )

    print(
        "Filename matches:",
        result["filename_matches"]
    )