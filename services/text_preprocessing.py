import re
from nltk.corpus import stopwords


def clean_text(text):
    """
    Basic NLP preprocessing for resume text.
    """

    # Convert to lowercase
    text = text.lower()

    # Keep technical characters such as +, #, . and -
    text = re.sub(r"[^a-z0-9+#.\s-]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


def tokenize_text(text):
    """
    Split cleaned text into tokens.
    """

    return text.split()


def remove_stopwords(tokens):
    """
    Remove common English stop words.
    """

    stop_words = set(stopwords.words("english"))

    return [
        token
        for token in tokens
        if token not in stop_words
    ]


def create_bigrams(tokens):
    """
    Create two-word phrases from tokens.
    """

    return [
        f"{tokens[i]} {tokens[i + 1]}"
        for i in range(len(tokens) - 1)
    ]


if __name__ == "__main__":

    sample_resume = """
    Python Developer with 2 years of experience.
    Worked with Flask, SQL, Machine Learning, C++, C#, .NET,
    Node.js, React.js, Spring Boot and NLP.
    """

    cleaned = clean_text(sample_resume)

    tokens = tokenize_text(cleaned)

    filtered_tokens = remove_stopwords(tokens)

    bigrams = create_bigrams(filtered_tokens)

    print("ORIGINAL:")
    print(sample_resume)

    print("\nCLEANED:")
    print(cleaned)

    print("\nTOKENS:")
    print(tokens)

    print("\nTOKENS AFTER STOP-WORD REMOVAL:")
    print(filtered_tokens)

    print("\nBIGRAMS:")
    print(bigrams)