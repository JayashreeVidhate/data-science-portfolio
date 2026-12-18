"""
Content-based recommender using TF-IDF + cosine similarity.
"""
import argparse
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_items(path="../data/items.csv"):
    return pd.read_csv(path)

def build_similarity(df):
    tfidf = TfidfVectorizer(stop_words="english", max_features=5000)
    matrix = tfidf.fit_transform(df["description"].fillna(""))
    return cosine_similarity(matrix)

def recommend(df, sim, title, top_n=5):
    idx = df.index[df["title"].str.lower() == title.lower()]
    if len(idx) == 0:
        return f"'{title}' not found."
    i = idx[0]
    scores = list(enumerate(sim[i]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:top_n+1]
    return df.iloc[[s[0] for s in scores]][["title", "genre"]]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--item", required=True)
    args = parser.parse_args()

    df = load_items()
    sim = build_similarity(df)
    print(recommend(df, sim, args.item))
