TECHNOLOGY_ALIASES = {

    "python": [
        "python"
    ],

    "nlp": [
        "nlp",
        "natural language processing",
        "nltk",
        "spacy",
        "rasa"
    ],

    "tf-idf": [
        "tf-idf",
        "tfidf",
        "tfidfvectorizer"
    ],

    "machine learning": [
        "machine learning",
        "sklearn",
        "scikit-learn",
        "tensorflow",
        "keras",
        "torch",
        "pytorch"
    ]
}


def find_technology_evidence(
    claimed_technologies,
    readme,
    repository_contents,
    code_text="",
    code_files=None
):
    """
    Find evidence for claimed technologies from:

    1. README
    2. Repository filenames
    3. Actual code

    Also records which files contain code evidence.
    """

    evidence = {}

    readme_text = (
        readme.lower()
        if readme
        else ""
    )

    code_text = (
        code_text.lower()
        if code_text
        else ""
    )

    if code_files is None:
        code_files = []

    filenames = []

    for item in repository_contents:

        filenames.append(
            item["name"].lower()
        )

    for technology in claimed_technologies:

        technology_lower = (
            technology.lower()
        )

        aliases = TECHNOLOGY_ALIASES.get(
            technology_lower,
            [technology_lower]
        )

        # =====================================
        # README evidence
        # =====================================

        readme_matches = []

        for alias in aliases:

            if alias in readme_text:

                readme_matches.append(
                    alias
                )

        # =====================================
        # Filename evidence
        # =====================================

        filename_matches = []

        for filename in filenames:

            for alias in aliases:

                if alias in filename:

                    filename_matches.append(
                        filename
                    )

                    break

        filename_matches = list(
            dict.fromkeys(
                filename_matches
            )
        )

        # =====================================
        # Combined code evidence
        # =====================================

        code_matches = []

        for alias in aliases:

            if alias in code_text:

                code_matches.append(
                    alias
                )

        # =====================================
        # Specific supporting files
        # =====================================

        supporting_files = []

        for file_data in code_files:

            filename = file_data[
                "filename"
            ]

            file_code = file_data[
                "code"
            ].lower()

            matched_aliases = []

            for alias in aliases:

                if alias in file_code:

                    matched_aliases.append(
                        alias
                    )

            if matched_aliases:

                supporting_files.append(
                    {
                        "filename": filename,
                        "matched_aliases":
                            matched_aliases
                    }
                )

        # =====================================
        # Store evidence
        # =====================================

        evidence[technology] = {

            "readme_match":
                bool(readme_matches),

            "readme_matches":
                readme_matches,

            "filename_matches":
                filename_matches,

            "code_match":
                bool(code_matches),

            "code_matches":
                code_matches,

            "supporting_files":
                supporting_files
        }

    return evidence