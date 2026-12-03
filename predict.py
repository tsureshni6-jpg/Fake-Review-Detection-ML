import joblib

# Load trained model and TF-IDF vectorizer
model = joblib.load("fake_review_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Get review from user
review = input("Enter a product review: ")

# Convert review into TF-IDF features
review_tfidf = vectorizer.transform([review])

# Predict
prediction = model.predict(review_tfidf)[0]

# Display result
if prediction == 1:
    print("\nResult: FAKE / SUSPICIOUS REVIEW")
else:
    print("\nResult: GENUINE REVIEW")