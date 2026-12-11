import json
import requests
from bs4 import BeautifulSoup

# 1. Fetch the webpage (HTTP request)
url = "http://quotes.toscrape.com/"
response = requests.get(url)

# 2. Parse HTML and extract quote tags
soup = BeautifulSoup(response.text, "html.parser")
data = []

for item in soup.find_all("div", class_="quote"):
    text = item.find("span", class_="text").get_text()
    author = item.find("small", class_="author").get_text()
    data.append({"quote": text, "author": author})

# 3. Save clean data into a JSON file
with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print(f"Done! Saved {len(data)} quotes to quotes.json")