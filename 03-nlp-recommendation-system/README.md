# NLP-Based Recommendation System

Hybrid recommender combining content-based (TF-IDF similarity) and collaborative filtering patterns using NLTK and Scikit-learn.

## Tech Stack
- Python, Pandas, NumPy
- Scikit-learn (TF-IDF, cosine similarity, SVD)
- NLTK (tokenization, stopword removal, stemming)

## Approach
1. Preprocess item text metadata (titles, descriptions, tags)
2. Build TF-IDF vectors
3. Compute cosine similarity between items
4. Combine with user rating patterns for hybrid scoring
5. Return top-N recommendations

## How to Run
```bash
pip install -r ../requirements.txt
python python/recommend.py --item "Interstellar"
```

## Dataset
Uses the free MovieLens 100K dataset — download from https://grouplens.org/datasets/movielens/
