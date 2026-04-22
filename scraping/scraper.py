"""
Books to Scrape - Full Scraper
Scrapes all 1000 books with: Title, Price, Rating, Availability,
Genre, Description, Image URL, Book URL

Requirements:
    pip install requests beautifulsoup4

Usage:
    python scrape_books.py
Output:
    books_toscrape.csv
"""

import csv
import time
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://books.toscrape.com/"
CATALOGUE = BASE + "catalogue/"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "Mozilla/5.0 (compatible; BookScraper/1.0)"})


def get(url, retries=3):
    for attempt in range(retries):
        try:
            r = SESSION.get(url, timeout=10)
            r.raise_for_status()
            return r.text
        except Exception as e:
            if attempt == retries - 1:
                print(f"  Failed: {url} — {e}")
                return ""
            time.sleep(1.5 * (attempt + 1))


def parse_listing_page(html, genre):
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for article in soup.select("article.product_pod"):
        title = article.h3.a["title"]
        price = article.select_one("p.price_color").text.strip().replace("£", "").replace("Â", "")
        rating_word = article.select_one("p.star-rating")["class"][1]
        rating = RATING_MAP.get(rating_word, 0)
        avail = article.select_one("p.availability").text.strip()
        rel = article.h3.a["href"].replace("../", "")
        url = CATALOGUE + rel
        img_src = article.select_one("img")["src"].replace("../../", "")
        image_url = BASE + img_src
        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": avail,
            "genre": genre,
            "image_url": image_url,
            "url": url,
            "description": "",
        })
    return books


def scrape_category(genre, slug):
    books = []
    page = 1
    while True:
        if page == 1:
            url = f"{BASE}catalogue/category/books/{slug}/index.html"
        else:
            url = f"{BASE}catalogue/category/books/{slug}/page-{page}.html"
        html = get(url)
        if not html:
            break
        soup = BeautifulSoup(html, "html.parser")
        books.extend(parse_listing_page(html, genre))
        if not soup.select_one("li.next"):
            break
        page += 1
    return books


def fetch_description(book):
    html = get(book["url"])
    if not html:
        return book
    soup = BeautifulSoup(html, "html.parser")
    desc_tag = soup.select_one("#product_description ~ p")
    book["description"] = desc_tag.text.strip() if desc_tag else ""
    return book


CATEGORIES = [
    ("Travel", "travel_2"),
    ("Mystery", "mystery_3"),
    ("Historical Fiction", "historical-fiction_4"),
    ("Sequential Art", "sequential-art_5"),
    ("Classics", "classics_6"),
    ("Philosophy", "philosophy_7"),
    ("Romance", "romance_8"),
    ("Womens Fiction", "womens-fiction_9"),
    ("Fiction", "fiction_10"),
    ("Childrens", "childrens_11"),
    ("Religion", "religion_12"),
    ("Nonfiction", "nonfiction_13"),
    ("Music", "music_14"),
    ("Default", "default_15"),
    ("Science Fiction", "science-fiction_16"),
    ("Sports and Games", "sports-and-games_17"),
    ("Add a comment", "add-a-comment_18"),
    ("Fantasy", "fantasy_19"),
    ("New Adult", "new-adult_20"),
    ("Young Adult", "young-adult_21"),
    ("Science", "science_22"),
    ("Poetry", "poetry_23"),
    ("Paranormal", "paranormal_24"),
    ("Art", "art_25"),
    ("Psychology", "psychology_26"),
    ("Autobiography", "autobiography_27"),
    ("Parenting", "parenting_28"),
    ("Adult Fiction", "adult-fiction_29"),
    ("Humor", "humor_30"),
    ("Horror", "horror_31"),
    ("History", "history_32"),
    ("Food and Drink", "food-and-drink_33"),
    ("Christian Fiction", "christian-fiction_34"),
    ("Business", "business_35"),
    ("Biography", "biography_36"),
    ("Thriller", "thriller_37"),
    ("Contemporary", "contemporary_38"),
    ("Spirituality", "spirituality_39"),
    ("Academic", "academic_40"),
    ("Self Help", "self-help_41"),
    ("Historical", "historical_42"),
    ("Christian", "christian_43"),
    ("Suspense", "suspense_44"),
    ("Short Stories", "short-stories_45"),
    ("Novels", "novels_46"),
    ("Health", "health_47"),
    ("Politics", "politics_48"),
    ("Cultural", "cultural_49"),
    ("Erotica", "erotica_50"),
    ("Crime", "crime_51"),
]


def main():
    print("Phase 1: Scraping category pages...")
    all_books = []
    for i, (genre, slug) in enumerate(CATEGORIES, 1):
        print(f"  [{i}/{len(CATEGORIES)}] {genre}")
        books = scrape_category(genre, slug)
        all_books.extend(books)

    print(f"\nFound {len(all_books)} books total.")
    print("Phase 2: Fetching descriptions (parallel)...")

    done = 0
    with ThreadPoolExecutor(max_workers=10) as ex:
        futures = {ex.submit(fetch_description, b): b for b in all_books}
        for future in as_completed(futures):
            future.result()
            done += 1
            if done % 50 == 0 or done == len(all_books):
                print(f"  {done}/{len(all_books)} descriptions fetched")

    print("\nWriting CSV...")
    fieldnames = ["Title", "Price (£)", "Rating (1-5)", "Availability",
                  "Genre", "Description", "Image URL", "URL"]
    with open("books_toscrape.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for b in all_books:
            writer.writerow({
                "Title": b["title"],
                "Price (£)": b["price"],
                "Rating (1-5)": b["rating"],
                "Availability": b["availability"],
                "Genre": b["genre"],
                "Description": b["description"],
                "Image URL": b["image_url"],
                "URL": b["url"],
            })

    print(f"Done! Saved {len(all_books)} books to books_toscrape.csv")


if __name__ == "__main__":
    main()