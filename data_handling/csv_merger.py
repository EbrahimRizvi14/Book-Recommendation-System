import pandas as pd

def merge_csv_files():
    
    books = pd.read_csv('data/books.csv', encoding='ISO-8859-1', sep=';', on_bad_lines='skip', engine='python')
    ratings = pd.read_csv('data/ratings.csv', encoding='ISO-8859-1', sep=';', on_bad_lines='skip', engine='python')
    users = pd.read_csv('data/users.csv', encoding='ISO-8859-1', sep=';', on_bad_lines='skip', engine='python')

    df = pd.merge(books, ratings, on='ISBN')
    df = pd.merge(df, users, on='User-ID')
    df = df[df["Book-Rating"] > 0]


    df = df.dropna()
    df = df.drop_duplicates()

    return df


if __name__ == "__main__":
    merged_df = merge_csv_files()
    merged_df.to_csv('data/merged_data.csv', index=False)