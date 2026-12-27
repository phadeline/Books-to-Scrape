import requests
import random
from bs4 import BeautifulSoup
import csv

url = 'https://books.toscrape.com'
links = []
#choice = ''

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
choice = int(input("Pick a number between 0 to 20: "))


my_choice = links[choice]


choice_url = (url +'/' + my_choice)
single_page = requests.get(choice_url)
print(single_page.status_code)

my_book = BeautifulSoup(single_page.text, 'html.parser')
title = my_book.find('h1').text
print(title)
price = my_book.select_one('p.price_color').text
in_Stock = my_book.select_one('p.instock.availability').text
description = my_book.select_one("#product_description + p")
UPC = my_book.find_all('td')[0].text
before_tax = my_book.find_all('td')[2].text
after_tax = my_book.find_all('td')[3].text
image_url= my_book.find('img').get('src')



fieldnames = ["Title", "before tax", "after tax", "Stock", "Description", "UPC", "URL", "image_url"]
with (open(f"{title}.csv", 'a', newline='') as file):

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"Title": title, "before tax": before_tax, "after tax": after_tax,
                     "Stock": in_Stock.strip(),
                     "Description": description, "UPC": UPC, "URL": choice_url, "image_url": image_url})













#











