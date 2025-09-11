#!/usr/bin/env python3
"""
Web Scraper for Page Titles
This script uses BeautifulSoup to scrape the titles of web pages.
"""

import requests
from bs4 import BeautifulSoup
import sys

def scrape_page_title(url):
    """
    Scrape the title of a webpage given its URL.
    
    Args:
        url (str): The URL of the webpage to scrape.
        
    Returns:
        str: The title of the webpage or an error message.
    """
    try:
        # Send a GET request to the URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract the title
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text().strip()
        else:
            return "No title found"
            
    except requests.exceptions.RequestException as e:
        return f"Error fetching the webpage: {e}"
    except Exception as e:
        return f"Error parsing the webpage: {e}"

def main():
    """
    Main function to run the scraper.
    """
    # Example URLs to scrape
    urls = [
        "https://www.python.org",
        "https://www.wikipedia.org",
        "https://github.com"
    ]
    
    print("Web Page Title Scraper")
    print("=" * 30)
    
    for url in urls:
        print(f"URL: {url}")
        title = scrape_page_title(url)
        print(f"Title: {title}")
        print("-" * 30)
    
    # Allow user to input custom URL
    if len(sys.argv) > 1:
        custom_url = sys.argv[1]
        print(f"Custom URL: {custom_url}")
        title = scrape_page_title(custom_url)
        print(f"Title: {title}")

if __name__ == "__main__":
    main()