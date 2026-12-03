from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model and TF-IDF vectorizer
model = joblib.load("fake_review_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


# Find suspicious patterns in the review
def find_reasons(review):
    reasons = []

    # Repeated words
    words = review.lower().split()

    if len(words) > 0:
        repeated_words = len(words) - len(set(words))

        if repeated_words >= 2:
            reasons.append("Repeated words detected")

    # Promotional language
    promo_words = [
        "buy now",
        "best ever",
        "limited offer",
        "must buy",
        "highly recommended"
    ]

    for word in promo_words:
        if word in review.lower():
            reasons.append("Promotional language detected")
            break

    # Excessive punctuation
    if review.count("!") >= 3:
        reasons.append("Excessive punctuation detected")

    return reasons


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    reasons = []
    fake_percentage = 0

    if request.method == "POST":

        review = request.form["review"]

        # Convert review into TF-IDF features
        review_vector = vectorizer.transform([review])

        # Predict Fake / Genuine
        prediction = model.predict(review_vector)[0]

        # Calculate Fake probability
        probability = model.predict_proba(review_vector)[0][1]
        fake_percentage = round(probability * 100, 2)

        # Find suspicious reasons
        reasons = find_reasons(review)

        if prediction == 1:
            result = "FAKE / SUSPICIOUS REVIEW"
        else:
            result = "GENUINE REVIEW"

    return render_template(
        "index.html",
        result=result,
        reasons=reasons,
        fake_percentage=fake_percentage
    )


if __name__ == "__main__":
    app.run(debug=True)