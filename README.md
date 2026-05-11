# Book Recommendation System

A full-stack book recommendation project that suggests similar books from a scraped book dataset. The backend uses FastAPI, pandas, and scikit-learn to build a content-based recommendation engine, while the frontend provides a simple browser interface for searching by book title.

The included dataset comes from [Books to Scrape](https://books.toscrape.com/) and contains book titles, genres, descriptions, ratings, prices, cover images, availability, and source URLs.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Installation](#installation)
- [Running the App](#running-the-app)
- [Using the Recommender](#using-the-recommender)
- [API Reference](#api-reference)
- [Dataset](#dataset)
- [Scraping Fresh Data](#scraping-fresh-data)
- [Important Files](#important-files)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)

## Features

- Recommends similar books based on title, genre, description, and rating.
- Uses TF-IDF vectorization to convert book metadata into numerical features.
- Uses cosine similarity to find books most similar to the selected title.
- Provides a FastAPI backend with a JSON recommendation endpoint.
- Serves a static HTML, CSS, and JavaScript frontend from the same backend.
- Includes a scraper for collecting book data from Books to Scrape.
- Displays recommended book covers, titles, ratings, and genres in the UI.

## Tech Stack

### Backend

- Python
- FastAPI
- Uvicorn
- pandas
- scikit-learn

### Scraping

- requests
- BeautifulSoup
- concurrent.futures for parallel description fetching

### Frontend

- HTML
- CSS
- JavaScript

## Project Structure

```text
Book Recommendation System/
|-- backend/
|   |-- data/
|   |   `-- books_toscrape.csv
|   |-- recommendation_system/
|   |   |-- recommender.py
|   |   `-- vectorizer.py
|   |-- scraping/
|   |   `-- scraper.py
|   `-- web.py
|-- frontend/
|   |-- index.html
|   |-- script.js
|   `-- styles.css
|-- main.py
|-- requirements.txt
`-- README.md
```

## How It Works

1. The backend loads `backend/data/books_toscrape.csv`.
2. `vectorizer.py` fills missing values and combines each book's title, genre, description, and rating into one text feature.
3. `TfidfVectorizer` converts the combined text into a TF-IDF matrix.
4. `cosine_similarity` compares every book against every other book.
5. When a user enters a title, `recommender.py` finds that book in the dataset.
6. The system returns the most similar books, excluding the selected book itself.
7. The frontend calls `/api/recommend` and renders the returned recommendations.

This is a content-based recommendation system. It does not need user accounts, user ratings, or purchase history. Recommendations are based only on book metadata.

## Installation

### 1. Clone or Open the Project

If you already have the project locally, open the project folder:

```bash
cd "Book Recommendation System"
```

### 2. Create a Virtual Environment

On Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the App

Start the FastAPI server from the project root:

```bash
uvicorn backend.web:app --reload
```

Then open this URL in your browser:

```text
http://127.0.0.1:8000
```

The backend serves both:

- the frontend page at `/`
- the recommendation API at `/api/recommend`

## Using the Recommender

Enter a book title that exists in the dataset. For example:

```text
A Light in the Attic
```

or:

```text
It's Only the Himalayas
```

The title must currently match a dataset title exactly. If the title is not found, the API returns a `404` error and the frontend shows an error message.

## API Reference

### Get Recommendations

```http
GET /api/recommend?title={book_title}&top_n={number}
```

### Query Parameters

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `title` | string | Yes | None | The exact book title to search for. |
| `top_n` | integer | No | `5` | Number of recommendations to return. |

### Example Request

```http
GET http://127.0.0.1:8000/api/recommend?title=A%20Light%20in%20the%20Attic
```

### Example Response

```json
{
  "title": "A Light in the Attic",
  "recommendations": [
    {
      "title": "Sharp Objects",
      "rating": 4,
      "image_url": "https://books.toscrape.com/...",
      "genre": "Mystery"
    }
  ]
}
```

### Error Responses

If the title is empty:

```json
{
  "detail": "Please provide a book title."
}
```

If the title does not exist in the dataset:

```json
{
  "detail": "Book not found."
}
```

## Dataset

The included CSV file is:

```text
backend/data/books_toscrape.csv
```

It contains these columns:

| Column | Description |
| --- | --- |
| `Title` | Book title. |
| `Price (GBP)` | Book price from Books to Scrape. The current CSV header uses the pound symbol. |
| `Rating (1-5)` | Numeric rating from 1 to 5. |
| `Availability` | Stock availability text. |
| `Genre` | Book category or genre. |
| `Description` | Book description used by the recommendation engine. |
| `Image URL` | Cover image URL. |
| `URL` | Original book page URL. |

The recommendation model currently uses:

- `Title`
- `Genre`
- `Description`
- `Rating (1-5)`

## Scraping Fresh Data

The scraper is located at:

```text
backend/scraping/scraper.py
```

It visits category pages on Books to Scrape, collects listing data, then fetches each book page to extract descriptions.

Run it with:

```bash
python backend/scraping/scraper.py
```

By default, the scraper writes:

```text
books_toscrape.csv
```

in the current working directory. To use the new file in the app, move or copy it to:

```text
backend/data/books_toscrape.csv
```

Then restart the FastAPI server so the dataset and similarity matrix are reloaded.

## Important Files

### `backend/web.py`

Creates the FastAPI app, loads the CSV dataset, builds the recommendation data, serves the frontend, and exposes the API endpoint.

### `backend/recommendation_system/vectorizer.py`

Prepares the book metadata and creates the TF-IDF matrix and cosine similarity matrix.

### `backend/recommendation_system/recommender.py`

Contains the main `recommend` function. It finds the selected book and returns the most similar books.

### `backend/scraping/scraper.py`

Scrapes book information from Books to Scrape and writes it to a CSV file.

### `frontend/index.html`

Defines the main browser interface.

### `frontend/script.js`

Sends recommendation requests to the backend and renders the returned books.

### `frontend/styles.css`

Styles the frontend layout, search form, and recommendation cards.

## Troubleshooting

### `ModuleNotFoundError`

Make sure dependencies are installed:

```bash
pip install -r requirements.txt
```

Also make sure the virtual environment is activated before running the server.

### `Book not found`

The current recommender checks for an exact title match. Use a title exactly as it appears in `backend/data/books_toscrape.csv`.

### Frontend Loads but Recommendations Fail

Make sure the app is being served through FastAPI:

```bash
uvicorn backend.web:app --reload
```

Opening `frontend/index.html` directly in the browser may not work correctly because the JavaScript calls the backend API at `/api/recommend`.

### Dataset Changes Do Not Appear

The dataset is loaded when the server starts. Restart Uvicorn after replacing or editing `backend/data/books_toscrape.csv`.

## Future Improvements

- Add fuzzy title matching so users do not need exact book titles.
- Add autocomplete suggestions from the dataset.
- Include price and availability in recommendation cards.
- Add tests for vectorization, recommendation behavior, and API responses.
- Cache or save the similarity matrix for faster startup on larger datasets.
- Add filters for genre, rating, or price range.
- Improve data cleaning for special characters in scraped text.
