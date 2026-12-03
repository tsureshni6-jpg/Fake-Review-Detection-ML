# 🛡️ Fake Review Detection Using Machine Learning

## 📌 Project Overview

Online shopping platforms rely heavily on customer reviews to build trust and help customers make purchasing decisions. However, fake and misleading reviews can influence customer choices.

**Fake Review Detection** is a Machine Learning-based project designed to classify online product reviews as Genuine or Fake/Suspicious.

The system analyzes review text, identifies suspicious linguistic patterns, and provides instant predictions through a web application.

## 🎯 Problem Statement

To develop an automated Machine Learning system that identifies fake and genuine product reviews, helping users recognize potentially misleading online reviews.

## 💡 Key Features

- Fake and Genuine Review Classification
- TF-IDF Text Feature Extraction
- Fake Risk Probability
- Suspicious Pattern Detection
- Repeated Word Identification
- Promotional Language Detection
- Excessive Punctuation Detection
- Flask-Based Web Application
- Instant Prediction Results

## 🛠️ Technologies Used

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| Feature Extraction | TF-IDF |
| Classification Algorithm | Logistic Regression |
| Data Processing | Pandas |
| Model Storage | Joblib |
| Development Tool | VS Code |

## 🤖 Machine Learning Algorithm

### 1. TF-IDF (Term Frequency–Inverse Document Frequency)

Used to convert review text into numerical features so that the Machine Learning model can process textual information.

### 2. Logistic Regression

Used as a binary classification algorithm to predict whether a product review is Fake or Genuine.

### 3. Rule-Based Pattern Detection

Additional rules identify suspicious patterns such as:
- Repeated words
- Promotional language
- Excessive punctuation

## ⚙️ Project Workflow

1. User enters a product review.
2. Flask receives the review text.
3. TF-IDF converts text into numerical features.
4. Logistic Regression predicts Fake or Genuine.
5. The system calculates fake-risk probability.
6. Rule-based detection identifies suspicious text patterns.
7. Results are displayed on the website.

## 📂 Project Structure

```text
Fake_Review_Detection/
│
├── app.py
├── train_model.py
├── predict.py
├── preprocess.py
├── check_dataset.py
├── Fake_Reviews.csv
├── fake_review_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
│
└── templates/
    └── index.html
```

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/tsureshni6-jpg/Fake-Review-Detection-ML.git
```

### Step 2: Navigate to Project Folder

```bash
cd Fake-Review-Detection-ML
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Open in Browser

```text
http://127.0.0.1:5000
```

## 👩‍💻 Team Members

- Sindhu P
- Priyadharshini K
- Kaviya S
- Sureshni T

## 🏆 Achievement

**Selected among the Top 10 Best Performances at Modelathon 2026.**

## 🔮 Future Enhancements

- Reviewer Behaviour Analysis
- Verified Purchase Analysis
- Duplicate Review Detection
- Burst Review Detection
- Rating Anomaly Detection
- Advanced Explainable AI
- Improved Detection Using Deep Learning

## 📌 Conclusion

This project demonstrates how Machine Learning and Natural Language Processing techniques can help identify potentially misleading product reviews and support more trustworthy online shopping experiences.

**One Problem. One Model. One Team. One Milestone. 🚀**
