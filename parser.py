import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (NoSuchElementException, TimeoutException)
from config import RATING_MAP

logger = logging.getLogger(__name__)

def parse_book_card(card) -> dict | None:
    """
    Parses a single book card element.
    """
    try:
        # Title
        title_element = card.find_element(By.CSS_SELECTOR, 'h3 a')
        title = title_element.get_attribute('title')

        # Price
        price_element = card.find_element(By.CSS_SELECTOR, '.price_color')
        price_text = price_element.text
        price = float(price_text.replace('£', '').strip())

        # Rating
        rating_element = card.find_element(By.CSS_SELECTOR, '.star-rating')
        rating_class = rating_element.get_attribute('class').split()
        rating_word = rating_class[-1] if len(rating_class) > 1 else 'One'
        rating = RATING_MAP.get(rating_word, 0)

        return {
            'title': title,
            'price': price,
            'rating': rating
        }

    except NoSuchElementException as e:
        logger.warning(f'Could not find element in book card: {e}')
        return None
    except (ValueError, IndexError) as e:
        logger.warning(f'Could not parse book card data: {e}')
        return None


def parse_page(driver, wait: WebDriverWait) -> list[dict]:
    wait.until(EC.presence_of_element_located((
        By.CSS_SELECTOR, '.product_pod'
    ))
    )

    cards = driver.find_elements(By.CSS_SELECTOR, 'article.product_pod')
    logger.debug(f'Found {len(cards)} cards')

    books = []

    for card in cards:
        book = parse_book_card(card)
        if book:
            books.append(book)

    return books

def go_next_page(driver, wait: WebDriverWait) -> bool:
    try:
        next_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'li.next a'))
        )

        url_bevore = driver.current_url
        next_button.click()
        wait.until(EC.url_changes(url_bevore))

        wait.until(
            EC.presence_of_element_located((
                By.CSS_SELECTOR, 'article.product_pod'
            ))
        )

        return True

    except TimeoutException:
        return False