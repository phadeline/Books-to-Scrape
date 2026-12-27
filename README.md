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
-  Run: python3 get_all_catalogues.py --> You will then see csv files being created in a catalagues folder and titled after each catalogue. This may take a while. 

## How to get a random book
-  Run: python3 randomnbook.py --> You will then be asked to pick a number between 0 to 20. This number will decide which book is chosen for you. A CSV file titled the same as the chosen book will be created. Images will be created in images folder.

## How to get a catalogue
- Run: python3 get_one_catalogue.py --> You will be asked to enter a number between 0 to 50. The number will decide which catalogue gets chosen. A CSV file titled same as the chosen catalogue will be created in a catalogue folder. Images will be created in images folder.




