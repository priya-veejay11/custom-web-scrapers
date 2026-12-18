import requests
from bs4 import BeautifulSoup
import csv
import re

all_sightings = []

url = "https://en.wikipedia.org/wiki/List_of_reported_UFO_sightings"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

response = requests.get(url, headers=headers)
print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")
tables = soup.find_all("table", class_="wikitable")
print(f"Tables found: {len(tables)}")

for index, table in enumerate(tables, start=1):
    table_headers = table.find("tr").find_all("th")
    header_names = [th.get_text(strip=True) for th in table_headers]
    print(f"Table {index}: {header_names}")

def clean_text(text):
    text = re.sub(r"\s*\[[^\]]*\]", "", text)
    text = re.sub(r"\s+([,;:.])", r"\1", text)
    text = re.sub(r"\bBC\s+E\b", "BCE", text)
    text = re.sub(r"-\s+", "-", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

for table in tables:
    rows = table.find_all("tr")[1:]
    for row in rows:
        cols = row.find_all(["td", "th"])
        if len(cols) == 4:
            row_data = [clean_text(col.get_text(" ", strip=True)) for col in cols]
            all_sightings.append(row_data)

with open("ufo_sightings_scraper.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Date", "Name", "Location", "Description"])
    writer.writerows(all_sightings)
    print(f"Saved {len(all_sightings)} sightings to csv!")
