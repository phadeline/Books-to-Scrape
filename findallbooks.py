from typing import final
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import csv
from pathlib import Path



begin_url = 'https://books.toscrape.com/catalogue/'
links =  []


#create a folder called my images
folder = Path("my_images")
folder.mkdir(parents=True, exist_ok=True)

folder_catalogues = Path("my_catalogues")
folder_catalogues.mkdir(parents=True, exist_ok=True)

#finds all the links to every book under all divs with class name div_container
def get_links_to_books(soup, joined_url):
 #splits the url everytime it finds a "/". Then joins the url but removes the end of the link
 #for example: if link ends in /index.html then /index.html is removed
    target = "/"
    n = 8
    url_remove_end = joined_url.split(target, n)
    remaining_url = target.join(url_remove_end[:n])
    print(remaining_url)
 #finds the catalogue title
    Catalogue_Title = soup.find('h1').text
 #There's a div that contains the links to each book displayed and this finds those links
    all_links_to_books = soup.select('div.image_container > a')
 #loops through all the links from above and specifically grabs the href value
    for link in all_links_to_books:
        # puts all the links in an array
        links.append(link.get("href"))

# if there's another page then go to that other page and find all books
    parent = soup.find("li", class_="next")
    if parent is not None:
#finds a href value that leads to the next page
        nextlink = parent.find('a', recursive=False).get('href')
#combines endpoint with base url to get the next page
        final_url = urljoin(remaining_url, nextlink)

#get response to next page
        next_page_response = requests.get(final_url)
        my_soup = BeautifulSoup(next_page_response.text, 'html.parser')
#calls the function again to get the books for the next page
        get_links_to_books(my_soup, final_url)
#if there is no next page then continue with creating the file
    else:
#creates csv file with the catalogue section as the title


        fieldnames = ["Title", "before tax", "after tax", "Stock", "Description", "UPC",
                      "Product_URL", "image_url"]
        with open( f"{folder_catalogues}/{Catalogue_Title}.csv", 'w', newline='' )as file:

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()


            for my_link in links:
#absolute path to the books were not given so had to remove ../ found in each href
                link = my_link.replace('../','')

                book_url = urljoin(begin_url, link)
                single_page = requests.get(book_url)
               # print(single_page.status_code)

                my_book = BeautifulSoup(single_page.text, 'html.parser')
                title = my_book.find('h1').text
                in_Stock = my_book.select_one('p.instock.availability').text
                description = my_book.select_one("#product_description + p")
                image_url= my_book.find('img').get('src')
                final_image_url = image_url.replace('../../', 'https://books.toscrape.com/')


                UPC = my_book.find_all('td')[0].text
                before_tax = my_book.find_all('td')[2].text
                after_tax = my_book.find_all('td')[3].text


                writer.writerow({"Title":title, "before tax": before_tax, "after tax": after_tax,
                                 "Stock": in_Stock.strip(),
                                 "Description": description.text, "UPC": UPC, "Product_URL": book_url,
                                 "image_url": final_image_url})

# create a file titled same as the book and add to folder my_images
                title_replace = title.replace('/', '')
                image_path = folder / f"{title_replace}.jpg"
                r_image = requests.get(final_image_url)
# Images are binary data rather than plain text, so you must write the raw bytes (write_bytes) rather than response.text.
                image_path.write_bytes(r_image.content)






