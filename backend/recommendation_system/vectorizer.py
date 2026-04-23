from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

def create_feature(df):
    df['Title'] = df['Title'].fillna('')
    df['Genre'] = df['Genre'].fillna('')
    df['Description'] = df['Description'].fillna('')
    df['Rating (1-5)'] = df['Rating (1-5)'].fillna(0).astype(str)
    df['features'] = (
        df['Title'] + " " +
        df['Genre'] + ' ' +
        df['Description'] + ' ' +
        df['Rating (1-5)']
    )

    df["features"] = df["features"].str.lower()

    return df

def create_tfidf_matrix(df):
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(df['features'])
    return tfidf_matrix

def compute_similarity(tfidf_matrix):
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    return cosine_sim

if __name__ == "__main__":
    df = create_feature(pd.read_csv('data/books_toscrape.csv'))
    tfidf_matrix = create_tfidf_matrix(df)
    cosine_sim = compute_similarity(tfidf_matrix)

    print(cosine_sim)