import csv
import logging
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from config import CSV_FILE, EXCEL_FILE

logger = logging.getLogger(__name__)

def save_to_csv(books: list[dict], filename: str = CSV_FILE):
    try:
        if not books:
            logger.warning('No books to save')
            return

        fieldnames = ['title', 'price', 'rating']

        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(books)

        logger.info(f'Saved {len(books)} books to {filename}')

    except Exception as e:
        logger.error(f'Could not save books to {filename}: {e}')


def save_to_excel(books: list[dict], filename: str = EXCEL_FILE):
    try:
        if not books:
            logger.warning('No books to save')
            return

        df = pd.DataFrame(books)

        # Rename for better display in Excel
        df_display = df.rename(columns={
            'title': 'Название',
            'price': 'Цена',
            'rating': 'Рейтинг'
        })

        # Calculate statistics using agg instead of add
        stats = df_display.groupby('Рейтинг')['Цена'].agg(
            Количество='count',
            Средняя_цена='mean',
            Минимальная_цена='min',
            Максимальная_цена='max'
        ).reset_index()

        # Round values for better readability
        for col in ['Средняя_цена', 'Минимальная_цена', 'Максимальная_цена']:
            stats[col] = stats[col].round(2)

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df_display.to_excel(writer, sheet_name='Books', index=False)
            stats.to_excel(writer, sheet_name='Statistics', index=False)

        logger.info(f'Saved {len(books)} books and statistics to {filename}')

    except Exception as e:
        logger.error(f'Could not save books to {filename}: {e}')
