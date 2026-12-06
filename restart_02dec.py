import requests
from bs4 import BeautifulSoup


url = "https://books.toscrape.com/"
titles = []
prices = []
for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all("article", class_='product_pod')
    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_="price_color").get_text(strip=True)
        titles.append(title)

#print(titles)        
        prices.append(price)
print("Total Books:", len(titles))
print("Total prices:", len(prices))

import csv

with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    writer.writerow(["Title", "Price"])

    for title, price in zip(titles, prices):
        clean_price = price.replace("Â£", "£")
        writer.writerow([title, clean_price])

