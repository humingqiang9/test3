import requests
from bs4 import BeautifulSoup
import random
import string
import sys

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

def scrape_page_title(url):
    """Scrape the title of a webpage"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        title = soup.title.string if soup.title else "No title found"
        return title.strip()
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"

def main():
    # Default URLs to scrape
    urls = [
        "https://www.python.org",
        "https://www.github.com",
        "https://www.stackoverflow.com",
        "https://www.wikipedia.org"
    ]
    
    # Allow custom URLs from command line arguments
    if len(sys.argv) > 1:
        urls = sys.argv[1:]
    
    print("Scraping page titles...")
    results = {}
    
    for url in urls:
        # Add protocol if missing
        if not url.startswith("http"):
            url = "https://" + url
            
        title = scrape_page_title(url)
        results[url] = title
        print(f"{url}: {title}")
    
    # Generate random filename
    filename = generate_random_filename()
    
    # Save results to file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("# Scraped Page Titles\n\n")
        for url, title in results.items():
            f.write(f"{url}: {title}\n")
    
    print(f"\nResults saved to {filename}")

if __name__ == "__main__":
    main()