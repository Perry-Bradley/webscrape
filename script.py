import requests
from bs4 import BeautifulSoup
import csv

# Base URL of the website
BASE_URL = "https://www.medicalspasupply.com"

# Function to scrape product data
def scrape_products():
    products = []
    page = 1

    while True:
        print(f"Scraping page {page}...")
        url = f"{BASE_URL}/products?page={page}"  # Adjust URL structure as needed
        response = requests.get(url)
        
        if response.status_code != 200:
            print("No more pages to scrape or encountered an error.")
            break

        soup = BeautifulSoup(response.text, 'html.parser')

        # Find product elements (adjust the selector based on the website's HTML structure)
        product_elements = soup.select('.product-item')  # Replace with the actual class or tag

        if not product_elements:
            break

        for product in product_elements:
            try:
                name = product.select_one('.product-title').text.strip()  # Adjust selector
                price = product.select_one('.product-price').text.strip()  # Adjust selector
                link = BASE_URL + product.select_one('a')['href']  # Adjust selector
                products.append({'name': name, 'price': price, 'link': link})
            except AttributeError:
                continue

        page += 1

    return products

# Function to save data to a CSV file
def save_to_csv(products, filename="products.csv"):
    keys = ['name', 'price', 'link']
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=keys)
        writer.writeheader()
        writer.writerows(products)
    print(f"Data saved to {filename}")

if __name__ == "__main__":
    products = scrape_products()
    if products:
        save_to_csv(products)
    else:
        print("No products found.")