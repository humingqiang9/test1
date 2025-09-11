#!/usr/bin/env python3
"""
Web Scraper for Page Titles
This script uses BeautifulSoup to scrape the titles of web pages.
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import sys

def scrape_page_title(url):
    """
    Scrape the title of a webpage.
    
    Args:
        url (str): The URL of the webpage to scrape.
        
    Returns:
        str: The title of the webpage or an error message.
    """
    try:
        # Add headers to mimic a real browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Send GET request to the URL
        response = requests.get(url, headers=headers, timeout=10)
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
        "https://www.github.com",
        "https://www.stackoverflow.com",
        "https://www.wikipedia.org"
    ]
    
    print("Web Page Title Scraper")
    print("=" * 30)
    
    for url in urls:
        print(f"\nURL: {url}")
        title = scrape_page_title(url)
        print(f"Title: {title}")
    
    # Allow user to input custom URL
    print("\n" + "=" * 30)
    custom_url = input("Enter a custom URL to scrape (or press Enter to skip): ").strip()
    
    if custom_url:
        # Add protocol if missing
        if not urlparse(custom_url).scheme:
            custom_url = "https://" + custom_url
            
        print(f"\nURL: {custom_url}")
        title = scrape_page_title(custom_url)
        print(f"Title: {title}")

if __name__ == "__main__":
    main()