import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Send request
response = requests.get(BASE_URL, headers=headers)

print("Status Code:", response.status_code)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all links
links = soup.find_all("a")

assessments = []

# Loop through links
for link in links:

    href = link.get("href")
    text = link.get_text(strip=True)

    # Filter useful assessment links
    if (
        href
        and "/products/assessments/" in href
        and text
        and len(text) > 5
        and "Assessments" not in text
        and "Solutions" not in text
        and "Learn More" not in text
        and "View" not in text
        and "Read More" not in text
    ):

        assessment = {
            "name": text,
            "url": "https://www.shl.com" + href
        }

        # Avoid duplicates
        if assessment not in assessments:
            assessments.append(assessment)

# Print total
print(f"\nTotal assessments found: {len(assessments)}\n")

# Print sample results
for item in assessments[:10]:
    print(item)

# Save JSON file
with open("data/shl_catalog.json", "w", encoding="utf-8") as f:
    json.dump(assessments, f, indent=4)

print("\nCatalog saved successfully!")