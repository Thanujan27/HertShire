import pandas as pd


# Load the resume dataset
df = pd.read_csv("Resume.csv")


# Display the first five resumes
print("FIRST 5 RESUMES:")
print(df.head())


# Display dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)


# Display column names
print("\nCOLUMNS:")
print(df.columns.tolist())


# Display data types
print("\nDATA TYPES:")
print(df.dtypes)


# Display missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Analyse resume categories
print("\nCATEGORY DISTRIBUTION:")
print(df["Category"].value_counts())

# Check for duplicate resume text
duplicate_resumes = df["Resume_str"].duplicated().sum()

print("\nDUPLICATE RESUMES:")
print(duplicate_resumes)

# Analyse resume length
df["word_count"] = df["Resume_str"].str.split().str.len()

print("\nRESUME WORD COUNT:")
print(df["word_count"].describe())

# Find resumes with no text
empty_resumes = df[df["word_count"] == 0]

print("\nEMPTY RESUMES:")
print(empty_resumes[["ID", "Category", "Resume_str"]])

# Find very short resumes
short_resumes = df[df["word_count"] < 50]

print("\nRESUMES WITH FEWER THAN 50 WORDS:")
print(short_resumes[["ID", "Category", "word_count"]])

# Show duplicated resume records
duplicates = df[df["Resume_str"].duplicated(keep=False)]

print("\nDUPLICATE RESUME RECORDS:")
print(duplicates[["ID", "Category", "Resume_str"]].to_string(index=False))

# Average resume length by category
print("\nAVERAGE RESUME WORD COUNT BY CATEGORY:")
print(
    df.groupby("Category")["word_count"]
    .agg(["count", "mean", "median", "min", "max"])
    .sort_values("mean", ascending=False)
)