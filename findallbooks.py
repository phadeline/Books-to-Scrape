from urllib.parse import urljoin

import requests

from bs4 import BeautifulSoup
import csv

start_url = 'https://books.toscrape.com'
links = []
choice = ''

#sends a get request to the url
response = requests.get(start_url)

#200 for good response, 400 for issue on my end
print(response.status_code)

#makes it possible to navigate/parse the html page and look for the tag you want
soup = BeautifulSoup(response.text, 'html.parser')


#finds all the links to every book under all divs with class name div_container
def get_links_to_books(soup) -> None:

    all_links_to_books = soup.select('div.image_container > a')
    for link in all_links_to_books:
        # puts all the links in an array
        links.append(link.get("href"))

# if there's another page then go to that other page and find all books
    parent = soup.find("li", class_="next")
    if parent is not None:
        nextlink = parent.find('a', recursive=False).get('href')
        next_url = urljoin(start_url, nextlink)
        next_page_response = requests.get(next_url)
        my_soup = BeautifulSoup(next_page_response.text, 'html.parser')
        get_links_to_books(my_soup)
    else:
        my_links(*links)





# chooses a link from array
def my_links(*links):
    fieldnames = ["Title", "Price", "Stock", "Description"]
    with open('books.csv', 'a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if file.tell() == 0:
            writer.writeheader()

        for my_link in links:

            single_page = requests.get(urljoin(start_url, my_link))
            print(single_page.status_code)

            my_book = BeautifulSoup(single_page.text, 'html.parser')
            title = my_book.find('h1')

            if my_book.find('p.price_color') is not None:
                price = my_book.find('p.price_color').text
            else:
                price = "unknown"

            if price is None or isinstance(price, str):
                in_Stock = "unknown"
            else:
                in_Stock = price.find_next_sibling().text

            if my_book.find(id = 'product_description') is None:
                description = "unknown"
            else:
                description = my_book.find(id = 'product_description').find_next_sibling('p').text

            writer.writerow({"Title":title.text, "Price":price,
            "Stock":in_Stock.strip(), "Description":description})


get_links_to_books(soup)
















    #






