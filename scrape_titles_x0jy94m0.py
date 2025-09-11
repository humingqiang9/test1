#!/usr/bin/env python3
"""
Script to scrape page titles from a list of URLs using BeautifulSoup
"""

import requests
from bs4 import BeautifulSoup
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"scrape_titles_{random_chars}.py"

def scrape_page_title(url):
    """
    Scrape the title of a webpage
    
    Args:
        url (str): The URL of the webpage
        
    Returns:
        str: The title of the webpage or an error message
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        title_tag = soup.find('title')
        
        if title_tag:
            return title_tag.get_text().strip()
        else:
            return "No title found"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    # List of example URLs to scrape
    urls = [
        "https://www.python.org",
        "https://www.github.com",
        "https://www.stackoverflow.com",
        "https://www.wikipedia.org",
        "https://www.reddit.com"
    ]
    
    print("Scraping page titles...")
    print("-" * 50)
    
    for url in urls:
        title = scrape_page_title(url)
        print(f"{url[:50]:<50} | {title}")

if __name__ == "__main__":
    # Generate and print a random filename (but we'll save this script with a fixed name)
    random_name = generate_random_filename()
    print(f"This script could be saved as: {random_name}")
    print("=" * 70)
    main()