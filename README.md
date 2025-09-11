# Web Scraper for Page Titles

This project contains a Python script that uses BeautifulSoup to scrape the titles of web pages.

## File Description

- `ukajfpbsap.py`: The main Python script that scrapes web page titles using BeautifulSoup and requests

## Requirements

- Python 3.x
- BeautifulSoup4
- Requests

## Installation

```bash
pip install beautifulsoup4 requests
```

## Usage

Run the script with:
```bash
python3 ukajfpbsap.py
```

The script will automatically scrape titles from several predefined websites and display the results. 
It will then prompt you to enter a custom URL to scrape.

## Features

- Scrapes titles from web pages
- Handles connection errors gracefully
- Allows custom URL input
- Uses appropriate headers to avoid being blocked by websites

## Note

Some websites may block requests from scripts due to bot protection mechanisms.