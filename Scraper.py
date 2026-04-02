import requests # type: ignore
from bs4 import BeautifulSoup # type: ignore

def get_price(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to load page. Status: {response.status_code}")
            return None
            
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Books to Scrape uses this class for prices
        price_element = soup.find("p", class_="price_color")
        
        if price_element:
            raw_price = price_element.get_text().strip()
    # Remove currency symbols (like £ or $)
            clean_price = raw_price.replace("£", "").replace("$", "")
            return float(clean_price)
        else:
            print("Could not find the price on this page.")
            return None
            
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# This URL will actually work
test_url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
print("Searching for price...")
price = get_price(test_url)
print(f"Found Price: {price}")