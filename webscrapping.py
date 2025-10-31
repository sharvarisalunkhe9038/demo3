from bs4 import BeautifulSoup as soup
import requests
import pandas as pd

headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get('https://books.toscrape.com/', headers=headers)
soup1 = soup(response.text, 'html.parser')

temp = soup1.find_all(attrs={'class':'col-xs-6 col-sm-4 col-md-3 col-lg-3'})

# Check one example
price = temp[1].find("p", class_="price_color").text
title = temp[1].h3.a["title"]
availability = temp[1].find("p", class_="instock availability").text.strip()

print(price, title, availability)

# Extract all
final_book = []
for book in temp:
    title = book.h3.a["title"]  
    price = book.find("p", class_="price_color").text
    available = book.find("p", class_="instock availability").text.strip()
    final_book.append({'title': title, 'price': price, 'available': available})

# Print and save
for b in final_book:
    print(b)

print(f"\nTotal books scraped: {len(final_book)}")

df = pd.DataFrame(final_book)
df.to_excel("books_data.xlsx", index=False)
print("\n✅ Excel file 'books_data.xlsx' saved successfully!")