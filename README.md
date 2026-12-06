# Books to Scrape — Python Pagination Web Scraper

A Python web scraping project that extracts book titles and prices from multiple pages of [Books to Scrape](https://books.toscrape.com/), using Requests and BeautifulSoup.

This project demonstrates multi-page scraping, HTML parsing, structured data extraction, and CSV export. It collects 60 book records across 3 pages and organizes the results into a clean dataset.

## Features

- Scrapes book titles and prices from multiple pages
- Uses Requests to fetch webpage content
- Uses BeautifulSoup to parse HTML
- Supports pagination across 3 pages
- Extracts 60 book records
- Exports structured data to CSV
- Includes an Excel-formatted output file
- Handles basic HTTP response checking

## Technologies Used

- Python
- Requests
- BeautifulSoup
- CSV
- HTML Parsing
- Web Scraping

## Project Files

| File | Description |
|---|---|
| `restart_02dec.py` | Main Python scraping script |
| `books_formatted.xlsx` | Formatted Excel dataset |
| `books60 p.png` | Screenshot of scraping output |
| `README.md` | Project documentation |
## Scraping Output

The scraper successfully extracted 60 book titles and prices across 3 pages.

![Books Scraper Output](books60%20p.png)
## Installation

Install Python 3 if it is not already installed.

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/samadch2/books-to-scrape-pagination-scraper.git
```

Open the project folder:

```bash
cd books-to-scrape-pagination-scraper
```

Run the scraper:

```bash
python restart_02dec.py
```

## Sample Output

| Title | Price |
|---|---|
| A Light in the Attic | £51.77 |
| Tipping the Velvet | £53.74 |
| Soumission | £50.10 |

## Project Results

- Pages scraped: 3
- Total books extracted: 60
- Titles collected: 60
- Prices collected: 60

## Learning Outcomes

This project helped strengthen practical skills in:

- Python web scraping
- Requests and HTTP responses
- BeautifulSoup HTML parsing
- Pagination
- Data extraction
- CSV data handling

## Disclaimer

This project is intended for educational and portfolio purposes. Always respect website terms of use and applicable scraping policies.

## Author

**Abdul Samad**

Junior Python Web Scraping Developer | Data Extraction Specialist

[GitHub Profile](https://github.com/samadch2)
