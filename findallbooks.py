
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
def get_links_to_books(soup, joined_url):
    target = "/"
    n = 8
    url_remove_end = joined_url.split(target, n)
    remaining_url = target.join(url_remove_end[:n])
    print(remaining_url)
    Catalogue_Title = soup.find('h1').text
    all_links_to_books = soup.select('div.image_container > a')
    for link in all_links_to_books:
        # puts all the links in an array
        links.append(link.get("href"))

# if there's another page then go to that other page and find all books
    parent = soup.find("li", class_="next")
    if parent is not None:

        nextlink = parent.find('a', recursive=False).get('href')

        final_url = urljoin(remaining_url, nextlink)


        next_page_response = requests.get(final_url)
        my_soup = BeautifulSoup(next_page_response.text, 'html.parser')
        get_links_to_books(my_soup, final_url)
    else:

        fieldnames = ["Title", "Price", "Stock", "Description"]
        with (open(f"{Catalogue_Title}.csv", 'a', newline='') as file):

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()


            for my_link in links:

                link = my_link.replace('../','')


                single_page = requests.get(urljoin(begin_url, link))
               # print(single_page.status_code)

                my_book = BeautifulSoup(single_page.text, 'html.parser')
                title = my_book.find('h1')
                price = my_book.select_one('p.price_color').text
                in_Stock = my_book.select_one('p.instock.availability').text
                description = my_book.select_one("#product_description + p")

                writer.writerow({"Title":title.text, "Price": price, "Stock": in_Stock.strip(), "Description": description})



















        #






