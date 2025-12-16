import requests

# API endpoint (returns products in JSON format)
url = "https://web-scraping.dev/api/products"

response = requests.get(url)
response.encoding = "utf-8"

data = response.json()

# Loop through products
for product in data["products"]:
    name = product["title"]
    price = product["price"]
    desc = product["description"]
    img = product["image"]

    print("Product Name:", name)
    print("Price:", price)
    print("Description:", desc)
    print("Image URL:", img)
    print("-" * 40)
