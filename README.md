# Selenium Book Scraper

A small Selenium-based scraper that collects book data from [books.toscrape.com](https://books.toscrape.com/) and saves the results to:

- `data/books_data.csv`
- `data/books_data.xlsx`

The project extracts for each book:

- `title`
- `price`
- `rating` (mapped from one to five stars)

## Features

- Automated browser setup with `webdriver-manager`
- Pagination support (up to `MAX_PAGES`)
- Robust parsing with basic error handling
- Export to both CSV and Excel
- Excel statistics sheet grouped by rating
- Error screenshot on failure (saved in `data/`)

## Project Structure

- `main.py` – entry point
- `scrapper.py` – scraping flow and orchestration
- `parser.py` – page/card parsing and next-page navigation
- `driver_setup.py` – Chrome WebDriver configuration
- `saver.py` – CSV/Excel export
- `config.py` – runtime configuration
- `requirements.txt` – Python dependencies

## Requirements

- Python 3.10+
- Google Chrome installed

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuration

Edit `config.py` if needed:

- `START_URL` – source website
- `TIMEOUT` – wait timeout for elements
- `MAX_PAGES` – max number of pages to scrape
- `HEADLESS` – `True` for background mode, `False` for visible browser

## Run

```powershell
python main.py
```

After completion, output files are available in the `data/` folder.

## Notes

- This project is intended for learning/demo purposes.
- Please respect website terms of use and robots policies when scraping.

<details>
<summary><strong>Deutsche Version (zum Ausklappen)</strong></summary>

### Selenium Book Scraper

Ein kleines, auf Selenium basierendes Scraping-Projekt, das Buchdaten von [books.toscrape.com](https://books.toscrape.com/) sammelt und in folgenden Dateien speichert:

- `data/books_data.csv`
- `data/books_data.xlsx`

Folgende Felder werden pro Buch extrahiert:

- `title`
- `price`
- `rating` (Zuordnung von einem bis fünf Sternen)

### Funktionen

- Automatisches Browser-Setup mit `webdriver-manager`
- Unterstützung für Pagination (bis `MAX_PAGES`)
- Robustes Parsing mit grundlegender Fehlerbehandlung
- Export nach CSV und Excel
- Excel-Statistikblatt gruppiert nach Bewertung
- Fehler-Screenshot bei Ausnahme (gespeichert in `data/`)

### Projektstruktur

- `main.py` – Einstiegspunkt
- `scrapper.py` – Scraping-Ablauf und Orchestrierung
- `parser.py` – Parsing von Seite/Karte und Navigation zur nächsten Seite
- `driver_setup.py` – Konfiguration des Chrome WebDrivers
- `saver.py` – Export nach CSV/Excel
- `config.py` – Laufzeitkonfiguration
- `requirements.txt` – Python-Abhängigkeiten

### Voraussetzungen

- Python 3.10+
- Google Chrome installiert

### Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Konfiguration

Bei Bedarf `config.py` anpassen:

- `START_URL` – Quellseite
- `TIMEOUT` – Wartezeit für Elemente
- `MAX_PAGES` – maximale Seitenanzahl
- `HEADLESS` – `True` für Hintergrundmodus, `False` für sichtbaren Browser

### Start

```powershell
python main.py
```

Nach Abschluss befinden sich die Ergebnisdateien im Ordner `data/`.

### Hinweise

- Das Projekt ist für Lern-/Demo-Zwecke gedacht.
- Bitte Nutzungsbedingungen und robots-Richtlinien der Zielseite beachten.

</details>