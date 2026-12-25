import findallbooks
import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup

start_url = 'https://books.toscrape.com'
catalogue_links = []
url_joins = []


response = requests.get(start_url)

#200 for good response, 400 for issue on my end
print(response.status_code)

#makes it possible to navigate/parse the html page and look for the tag you want
soup = BeautifulSoup(response.text, 'html.parser')

#finds the li children of the third ul element as that is where the links to the catalogues are

second_ul = soup.find_all("ul")[2].findChildren('li')

#loops through catalogue li to find all the href links
for ul_li in second_ul:
    catalogue_links.append(ul_li.find('a').get('href'))

#looks through every catalogue link one by one to create am absolute path to the url

for link in catalogue_links:
    joined_url = urljoin(start_url, link)
    url_joins.append(joined_url)
    catalogue_response = requests.get(joined_url)
    one_catalogue_soup = BeautifulSoup(catalogue_response.text, 'html.parser')

 # calls function from findallbooks.py : passes the soup and the joined url
    findallbooks.get_links_to_books(one_catalogue_soup, joined_url)


