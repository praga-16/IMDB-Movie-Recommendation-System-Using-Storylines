import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

def train():
    # ✅ Load cleaned dataset
    df = pd.read_csv("clean_movies.csv")

    # 🔍 Debug check (IMPORTANT)
    print("Columns:", df.columns)

    # ✅ Ensure clean_story exists
    if "clean_story" not in df.columns:
        print("⚠️ 'clean_story' not found — generating it now...")
        df["clean_story"] = df["Storyline"].apply(clean_text)

    # 🔥 TF-IDF with optimized settings
    vectorizer = TfidfVectorizer(
        max_features=5000,
        stop_words='english',
        ngram_range=(1,2)
    )

    # Train model
    tfidf_matrix = vectorizer.fit_transform(df["clean_story"])

    # Save model
    with open("tfidf.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    with open("vectors.pkl", "wb") as f:
        pickle.dump(tfidf_matrix, f)

    print("✅ Model trained and saved successfully!")
    print("📊 Shape of TF-IDF matrix:", tfidf_matrix.shape)

if __name__ == "__main__":
    train()