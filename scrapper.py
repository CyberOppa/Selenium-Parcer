import logging
import time
import os
from selenium.webdriver.support.ui import WebDriverWait

from config import START_URL, TIMEOUT, MAX_PAGES, DATA_DIR
from driver_setup import create_driver
from parser import parse_page, go_next_page
from saver import save_to_csv, save_to_excel

logging.basicConfig(
    level=logging.INFO
)

logger = logging.getLogger(__name__)

def collect_books() -> list[dict]:
    driver = create_driver()
    wait = WebDriverWait(driver, TIMEOUT)

    all_books = []
    page_num = 1

    try:
        driver.get(START_URL)
        logger.info(f'Opened {START_URL}')
        logger.info('-'*30)

        while page_num <= MAX_PAGES:
            logger.info(f'Page {page_num} | {driver.current_url}')

            books_on_page = parse_page(driver, wait)
            all_books.extend(books_on_page)

            logger.info(
                f'Found {len(books_on_page)} books on page {page_num}. '
                f'Total {len(all_books)}'
            )

            if not go_next_page(driver, wait):
                logger.info('_'*30)
                logger.info('No more pages')
                break

            page_num += 1

    except Exception as e:
        logger.error(f'Could not collect books: {e}')
        screenshot_path = os.path.join(DATA_DIR, f'error_page_{page_num}.png')
        driver.save_screenshot(screenshot_path)
        logger.info(f'Error screenshot saved to {screenshot_path}')
    finally:
        driver.quit()
        logger.info('Browser closed')
    
    return all_books


def main():
    start_time = time.time()
    
    books = collect_books()

    if not books:
        logger.error('Not successfully collected books')
        return

    save_to_csv(books)
    save_to_excel(books)
    
    end_time = time.time()
    duration = end_time - start_time
    logger.info(f'--- Finished in {duration:.2f} seconds ---')


if __name__ == '__main__':
    main()