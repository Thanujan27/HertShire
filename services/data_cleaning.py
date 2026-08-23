import pandas as pd


# Load the raw dataset
input_file = "Resume.csv"
output_file = "data/cleaned_resumes.csv"

df = pd.read_csv(input_file)

print("Original dataset size:")
print(df.shape)


# Remove resumes with empty text
df = df[df["Resume_str"].fillna("").str.strip() != ""]

print("\nAfter removing empty resumes:")
print(df.shape)


# Remove exact duplicate resume text
df = df.drop_duplicates(
    subset="Resume_str",
    keep="first"
)

print("\nAfter removing exact duplicates:")
print(df.shape)


# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaned dataset saved to:")
print(output_file)

# Verify the cleaned dataset
cleaned_df = pd.read_csv(output_file)

print("\nCLEANED DATASET VERIFICATION:")
print("Shape:", cleaned_df.shape)

print("\nEmpty resumes:")
print(
    cleaned_df["Resume_str"]
    .fillna("")
    .str.strip()
    .eq("")
    .sum()
)

print("\nDuplicate resumes:")
print(
    cleaned_df["Resume_str"]
    .duplicated()
    .sum()
)