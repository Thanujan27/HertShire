import pandas as pd
import string
from nltk.corpus import stopwords


# -----------------------------------
# 1. Load the resume dataset
# -----------------------------------

df = pd.read_csv("data/sample_resumes.csv")


# -----------------------------------
# 2. Read the job description
# -----------------------------------

with open("data/sample_job.txt", "r") as file:
    job_description = file.read()


# -----------------------------------
# 3. Preprocess the job description
# -----------------------------------

job_description = job_description.lower()

job_description = job_description.translate(
    str.maketrans("", "", string.punctuation)
)

job_words = job_description.split()


# -----------------------------------
# 4. Remove stop words from the job
# -----------------------------------

stop_words = set(stopwords.words("english"))

job_words = [
    word for word in job_words
    if word not in stop_words
]

job_set = set(job_words)


# -----------------------------------
# 5. Process every candidate
# -----------------------------------

for index, row in df.iterrows():

    resume = row["resume_text"]

    # Convert resume to lowercase
    resume = resume.lower()

    # Remove punctuation
    resume = resume.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Tokenise resume
    resume_words = resume.split()

    # Remove stop words
    resume_words = [
        word for word in resume_words
        if word not in stop_words
    ]

    # Convert resume words to a set
    resume_set = set(resume_words)

    # Find matching keywords
    matching_words = job_set.intersection(resume_set)

    # Calculate score
    matching_keyword_count = len(matching_words)
    total_job_keywords = len(job_set)

    keyword_score = (
        matching_keyword_count / total_job_keywords
    ) * 100

    # Display result
    print("Candidate ID:", row["id"])
    print("Category:", row["category"])
    print("Matching Keywords:", matching_words)
    print("Keyword Score:", f"{keyword_score:.2f}%")
    print("--------------------")