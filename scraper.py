import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

data = []

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

for page in range(1, 3):

    if page == 1:
        url = "https://books.toscrape.com/"
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        name = book.h3.a["title"]

        price = book.find(
            "p",
            class_="price_color"
        ).text.replace("Â£", "")

        price = float(price)

        rating = book.find(
            "p",
            class_="star-rating"
        )["class"][1]

        rating = rating_map[rating]

        data.append([name, price, rating])


df = pd.DataFrame(
    data,
    columns=["Book Name", "Price", "Rating"]
)

print(df)

print("\nTotal Books Scraped:", len(df))

df.to_csv("books_40_clean.csv", index=False)

print("\nCSV file created successfully!")

print("Saved at:", os.path.abspath("books_40_clean.csv"))