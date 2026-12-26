# Books to Scrape
Books to scrape allows the user to obtain details (prices, description, product url, image, book title ect) of a single book, all books in a specific catalogue or all books in all catalogues through web scraping and saves the information in a csv file.  

## How to get Started
- dependencies : python, requests, Beautiful Soup, git, pycharm or VSCode
  
### Installation: 
-   After installing python, open VSCode or Pycharm and git clone the project in a new folder.
-   Open a virtual environment before installing dependencies:
   1. python3 -m venv .venv
   2. source .venv/bin/activate
-   To install all dependencies found in requirements.txt file, run:
   1. python -m pip install -r requirements.txt

## How to get all books from all catalogues
-  after installation step, open a terminal in your virtual environment for the project file get_all_catalogues.py
-  Run: python3 get_all_catalogues.py --> You will then see csv files being created and titled after each catalogue. This may take a while. 

## How to get a random book
-  Run: python3 randomnbook.py --> You will then see csv files being created and titled after the book name.





