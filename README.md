# 🎬 IMDB Movie Recommendation System Using Storylines

## 📌 Overview
This project is a **content-based movie recommendation system** that suggests similar movies based on storyline input using Natural Language Processing (NLP).

---

## 🚀 Features
- 📊 Dataset of **9600+ movies**
- 🧹 Text preprocessing (cleaning, stopword removal)
- 🧠 TF-IDF vectorization with **bigram support**
- 📐 Cosine similarity for recommendations
- 🎬 Interactive UI using **Streamlit**
- ⚡ Fast and efficient recommendation engine

---

## 🛠️ Tech Stack
- Python
- Pandas
- Scikit-learn
- Streamlit
- NLP (TF-IDF)

---

## ⚙️ How It Works

1. User enters a movie storyline  
2. Text is preprocessed  
3. Converted into TF-IDF vector  
4. Compared with dataset using cosine similarity  
5. Top 5 similar movies are displayed  

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```


## output
```
📊 Example Input
A man escapes prison and finds hope and redemption
```
<img width="1918" height="1034" alt="image" src="https://github.com/user-attachments/assets/f4ba30bd-bbb1-4b89-ae5d-2fd0808db00c" />
<img width="1919" height="1027" alt="image" src="https://github.com/user-attachments/assets/b3652797-2210-4d0a-bdde-b051fb5f32e4" />
