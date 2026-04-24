from .vectorizer import create_feature, create_tfidf_matrix, compute_similarity
import pandas as pd


def recommend(title, df, similarity, top_n=5):
    if title not in df['Title'].values:
        return ["book not found"]

    idx = df[df['Title'] == title].index[0]

    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    results = []
    for i in scores[1:top_n+1]:
        book = df.iloc[i[0]]
        results.append(
            {
                "title": book["Title"],
                "rating": int(book["Rating (1-5)"]),
                "image_url": book["Image URL"],
                "genre": book["Genre"],
            }
        )

    return results

if __name__ == "__main__":
    df = create_feature(pd.read_csv('data/books_toscrape.csv'))
    tfidf_matrix = create_tfidf_matrix(df)
    cosine_sim = compute_similarity(tfidf_matrix)

    title = "A Light in the Attic"
    recommendations = recommend(title, df, cosine_sim)
    recom = ""
    for i in recommendations:
        recom += i["title"] + ", "
    print(f"Recommendations for '{title}': {recom}")
