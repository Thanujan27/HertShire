import pandas as pd

df = pd.read_csv("Resume.csv")

# print(df.head())
print(df.shape)
print(df['Category'].value_counts())