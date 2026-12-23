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


second_ul = soup.find_all("ul")[2].findChildren('li')


for ul_li in second_ul:
    catalogue_links.append(ul_li.find('a').get('href'))


for link in catalogue_links:
    joined_url = urljoin(start_url, link)
    url_joins.append(joined_url)
    catalogue_response = requests.get(joined_url)
    one_catalogue_soup = BeautifulSoup(catalogue_response.text, 'html.parser')

    findallbooks.get_links_to_books(one_catalogue_soup, joined_url)


