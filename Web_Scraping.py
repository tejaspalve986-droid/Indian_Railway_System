# import requests

# url ="https://quotes.toscrape.com"
# response =requests.get(url)

# print(response.status_code)
# print(response.text[:500])

#(Parsing Html): ------------------------------------------------------------------------

# from bs4 import BeautifulSoup

# html = """
# <html>
# <body>
#     <h1>Welcome to Python</h1>
#     <p>Learning Web Scraping</p>
# </body>
# </html>
# """

# soup = BeautifulSoup(html, "html.parser")

# print(soup.h1.text)
# print(soup.p.text)

# SCRAPING QUOTES AND AUTHORS ------------------------------------------------------------- 

# import requests
# from bs4 import BeautifulSoup

# # Step 1 : Send Request 
# url ="https://quotes.toscrape.com/"
# response =requests.get(url)

# # Step 2: Parse HTML
# soup = BeautifulSoup(response.text,"html.parser")

# # step 3: Extract quotes and authors
# quotes =soup.find_all("span",class_="text")
# authors =soup.find_all("small",class_="author")

# # step 4: Display results

# for quote,author in zip(quotes,authors):
#     print(f"{author.text} said:{quote.text}")

# Scraping Titles and Price ------------------------------------------------------------------

# import requests 
# from bs4 import BeautifulSoup

# url ="https://books.toscrape.com/"
# response = requests.get(url)
# soup = BeautifulSoup(response.text,"html.parser")

# books = soup.find_all("article",class_="product_pod")

# for book in books :
#     title = book.h3.a["title"]
#     price = book.find("p",class_="price_color").text
#     print(f"{title}-{price}")

# Scraping Table Data ------------------------------------------------------------------
# import requests
# from bs4 import BeautifulSoup

# url = "https://www.w3schools.com/html/html_tables.asp"
# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")

# table = soup.find("table", id="customers")
# rows = table.find_all("tr")

# for row in rows:
#     cells = row.find_all(["th", "td"])
#     data = [cell.text.strip() for cell in cells]
#     print(data)

# save scraped data to csv

import requests
from bs4 import BeautifulSoup
import csv
url ="https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text,"html.parser")

quotes =soup.find_all("span",class_="text")
authors =soup.find_all("small",class_="author")

with open("quotes.csv","w",newline="",encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote","Author"])
    for quote,author in zip (quotes,authors):
        writer.writerow([quote.text,author.text])

print("Quotes saved to quotes.csv")