from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Python developer with machine learning experience",
    "Java developer with Spring Boot experience",
    "Python machine learning NLP data scientist"
]

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(documents)

print("Features:")
print(vectorizer.get_feature_names_out())

print("\nTF-IDF Matrix:")
print(matrix.toarray())