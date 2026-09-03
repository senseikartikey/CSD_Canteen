# CSD Canteen car price scraper

A small Python scraper that pulls the **CSD (Canteen Stores Department) car price list**
from [cars24.com](https://www.cars24.com/article/csd-car-price-list/) and writes it to a CSV.

The CSD runs subsidised car sales for Indian armed-forces personnel, and the price
tables are published as an HTML article rather than a downloadable file. This script
locates the "CSD Car Prices List" table on the page, parses each row, and saves a
clean spreadsheet you can sort and filter.

## Files

| File | Purpose |
|------|---------|
| `canteen.py` | The scraper: fetches the page, parses the price table, writes the CSV. |
| `csd_car_list.csv` | Example output from a previous run. |

## Usage

```bash
pip install requests beautifulsoup4
python canteen.py
```

The script writes/overwrites `csd_car_list.csv` in the working directory.

## Notes

- Scrapes a third-party page, so it will break if cars24 changes their markup or
  the heading text ("CSD Car Prices List for 2025").
- For personal/reference use; check the source site's terms before large-scale scraping.
