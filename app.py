import streamlit as st
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity
import re

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(page_title="Movie Recommender", layout="wide")

# -----------------------------
# Load files (cached)
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("clean_movies.csv")

@st.cache_data
def load_model():
    with open("tfidf.pkl", "rb") as f:
        return pickle.load(f)

@st.cache_data
def load_vectors():
    with open("vectors.pkl", "rb") as f:
        return pickle.load(f)

# -----------------------------
# Text cleaning (same as training)
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

# -----------------------------
# Load everything
# -----------------------------
df = load_data()
vectorizer = load_model()
vectors = load_vectors()

# -----------------------------
# UI
# -----------------------------
st.title("🎬 Movie Recommendation System")
st.markdown("### Find similar movies based on storyline")

user_input = st.text_area("✍️ Enter a movie storyline:")

# -----------------------------
# Recommendation logic
# -----------------------------
if st.button("🔍 Recommend"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter a storyline")
    else:
        cleaned = clean_text(user_input)

        input_vec = vectorizer.transform([cleaned])

        similarity = cosine_similarity(input_vec, vectors)[0]

        # Top 5 results
        indices = similarity.argsort()[-5:][::-1]

        st.subheader("🎯 Top Recommendations")

        for idx in indices:
            st.markdown(f"""
            ### 🎥 {df.iloc[idx]['Movie Name']}
            ⭐ Similarity Score: {round(similarity[idx], 3)}
            
            📖 {df.iloc[idx]['Storyline'][:200]}...
            """)
            st.write("---")                                                                                 ``