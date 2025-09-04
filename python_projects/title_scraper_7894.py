#!/usr/bin/env python3
"""
Web Scraper for Page Titles
This script uses BeautifulSoup to scrape page titles from websites.
"""

import requests
from bs4 import BeautifulSoup
import sys
import random

def scrape_page_title(url):
    """
    Scrape the title of a webpage given its URL.
    
    Args:
        url (str): The URL of the webpage to scrape.
        
    Returns:
        str: The title of the webpage or an error message.
    """
    try:
        # Add a user agent to avoid being blocked by some websites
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
            # Try to get the first h1 as fallback
            h1_tag = soup.find('h1')
            if h1_tag:
                return f"No <title> tag found. First <h1> content: {h1_tag.get_text().strip()}"
            else:
                return "No title or heading found"
                
    except requests.exceptions.RequestException as e:
        return f"Error fetching the webpage: {e}"
    except Exception as e:
        return f"Error parsing the webpage: {e}"

def main():
    """Main function to demonstrate the scraper with example URLs."""
    # Example URLs to scrape
    urls = [
        "https://httpbin.org/html",
        "https://example.com/",
        "https://httpbin.org/json"
    ]
    
    print("Web Page Title Scraper")
    print("=" * 30)
    
    # If command line arguments are provided, use those instead
    if len(sys.argv) > 1:
        urls = sys.argv[1:]
    
    # Scrape titles for all URLs
    for url in urls:
        print(f"URL: {url}")
        title = scrape_page_title(url)
        print(f"Title: {title}")
        print("-" * 30)

if __name__ == "__main__":
    main()