import requests
import random
from bs4 import BeautifulSoup
import csv

url = 'https://books.toscrape.com'
links = []
choice = ''

#sends a get request to the url
response = requests.get(url)

#200 for good response, 400 for issue on my end
print(response.status_code)

#makes it possible to navigate/parse the html page and look for the tag you want
soup = BeautifulSoup(response.text, 'html.parser')

#finds all the links to every book under all divs with class name div_container
all_links = soup.select('div.image_container > a')
for link in all_links:
#puts all the links in a array
    links.append(link.get("href"))


#randomly chooses a link from array
if links:
    choice = random.choice(links)
    print(choice)

single_page = requests.get(url +'/' + choice)
print(single_page.status_code)

my_book = BeautifulSoup(single_page.text, 'html.parser')
title = my_book.find('h1')
print(title.text)
price = my_book.select_one('p.price_color').text
in_Stock = my_book.select_one('p.instock.availability').text
description = my_book.select_one("#product_description + p")




with open('book.csv', 'w', newline = '') as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "quantity in stock", "description"])
    writer.writerow({"Tile": title.text, "Price": price.text, "quantity in stock": in_Stock.strip(),
                     "description": description})















#











