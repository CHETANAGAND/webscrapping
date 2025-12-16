import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

URL = "https://web-scraping.dev/products"
HEADERS = {'User-Agent': 'Mozilla/5.0'}
scraped = []


def fetch_and_parse(url):
    print(f"--- Fetching {url} ---")
    time.sleep(1)
    resp = requests.get(url, headers=HEADERS)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


def extract_product_data(soup):
    product_containers = soup.select("div.product")

    if not product_containers:
        print("❌ No product containers found.")
        return

    for product in product_containers:

        # TITLE
        title_tag = product.select_one("h3")
        title = title_tag.get_text(strip=True) if title_tag else "N/A"

        # DESCRIPTION
        desc_tag = product.select_one(".description")
        description = desc_tag.get_text(strip=True) if desc_tag else "N/A"

        # PRICE
        price_tag = product.select_one(".price")
        price_raw = price_tag.get_text(strip=True) if price_tag else "N/A"

        scraped.append({
            "Title": title,
            "Description": description,
            "Price_Raw": price_raw
        })

    print(f"✔ Successfully scraped {len(scraped)} products.")


def clean_and_save(data):
    df = pd.DataFrame(data)

    # Clean price column
    df["Price"] = (
        df["Price_Raw"]
        .str.replace("$", "", regex=False)
        .astype(float)
    )

    # Save files
    df.to_csv("products_output_cleaned.csv", index=False, encoding="utf-8")
    df.to_excel("products_output_cleaned.xlsx", index=False)

    print("\n✅ Files saved successfully!")
    print(df.head())


# MAIN
if __name__ == "__main__":
    soup = fetch_and_parse(URL)
    extract_product_data(soup)
    clean_and_save(scraped)