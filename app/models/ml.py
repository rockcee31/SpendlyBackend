import pandas as pd 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("data/training_data.csv")

# Feature and Labels
X = df["Description"]

Y = df["Category"]

# Vectorization
vectorizer = TfidfVectorizer(ngram_range=(1,2))


X_vec = vectorizer.fit_transform(X)


model = LogisticRegression(max_iter = 200)
model.fit(X_vec,Y)


def predict_category_with_confidence(text):
    text = text.lower()
    text_vec = vectorizer.transform([text])

    prediction = model.predict(text_vec)[0]
    probs = model.predict_proba(text_vec)

    confidence = max(probs[0])

    return prediction, round(confidence, 2)