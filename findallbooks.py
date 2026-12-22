
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import csv

begin_url = 'https://books.toscrape.com/catalogue/'
links =  []
#sends a get request to the url


#200 for good response, 400 for issue on my end


#makes it possible to navigate/parse the html page and look for the tag you want



#finds all the links to every book under all divs with class name div_container
def get_links_to_books(soup):

    all_links_to_books = soup.select('div.image_container > a')
    for link in all_links_to_books:
        # puts all the links in an array
        links.append(link.get("href"))

# if there's another page then go to that other page and find all books
    parent = soup.find("li", class_="next")
    if parent is not None:
        nextlink = parent.find('a', recursive=False).get('href')
        next_url = urljoin(begin_url, nextlink)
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

            link = my_link.replace('../','')

            single_page = requests.get(urljoin(begin_url, link))
            print(single_page.status_code)

            my_book = BeautifulSoup(single_page.text, 'html.parser')
            title = my_book.find('h1')
            price_color = my_book.find('p.price_color')

            if price_color is None:
                price = "unknown"
            else:
                price = price_color.text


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



















    #






