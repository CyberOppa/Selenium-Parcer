import os

START_URL = 'https://books.toscrape.com/'

# maximal await time to show element
TIMEOUT = 15

MAX_PAGES = 50

# Ensure data directory exists
DATA_DIR = 'data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

CSV_FILE = os.path.join(DATA_DIR, 'books_data.csv')
EXCEL_FILE = os.path.join(DATA_DIR, 'books_data.xlsx')

# True - open in background, False - open in browser
HEADLESS = False

RATING_MAP = {
    'One': 1,
    'Two': 2,
    'Three': 3,
    'Four': 4,
    'Five': 5
}