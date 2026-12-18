# UFO Sightings Web Scraper

A Python web scraper that extracts historical reported UFO sightings from Wikipedia, cleans the text using regular expressions (`re`), and exports the structured data into a CSV file.

## Features
- Fetches Wikipedia tables using `requests` with a custom `User-Agent` header.
- Parses all 7 structured HTML tables using `BeautifulSoup`.
- Cleans raw scraped text with a reusable `clean_text()` helper using regex:
  - Strips Wikipedia footnote markers (e.g., `[1]`, `[a]`).
  - Fixes spacing before punctuation (`,`, `;`, `:`, `.`).
  - Normalizes `BC E` to `BCE` and removes extra spaces after hyphens in dates.
  - Collapses multiple spaces and trims whitespace.
- Saves **137 sightings** into `ufo_sightings_scraper.csv`.

## Dataset Columns
| Column | Description |
| :--- | :--- |
| `Date` | Date or era of the reported sighting |
| `Name` | Name or title of the event |
| `Location` | Region, country, or specific place |
| `Description` | Summary of the reported sighting |

## Tech Stack
- **Python 3**
- `requests`
- `beautifulsoup4`
- `csv` (built-in)
- `re` (built-in)

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt