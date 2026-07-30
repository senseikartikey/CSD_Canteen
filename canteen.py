import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.cars24.com/article/csd-car-price-list/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36"
}

def fetch_page(url):
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.text
    return None

def parse_csd_table(html):
    soup = BeautifulSoup(html, "html.parser")
    car_data = []

    # Find the heading with the text "CSD Car Prices List for 2025"
    heading = soup.find(lambda tag: tag.name in ["h2", "h3"] and "CSD Car Prices List for 2025" in tag.text)
    if not heading:
        print("❌ Could not find the heading for CSD Car Prices List")
        return []

    # The table is usually immediately after this heading
    table = heading.find_next("table")
    if not table:
        print("❌ Could not find the table after the heading")
        return []

    rows = table.find_all("tr")[1:]  # skip header
    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 2:
            company = cols[0].get_text(strip=True)
            car_name = cols[1].get_text(strip=True)
            price = cols[2].get_text(strip=True) if len(cols) > 2 else ""

            # Placeholder pros, cons, and rating
            pros = "Good mileage, Comfortable"
            cons = "High maintenance cost"
            rating = round(5 + 5 * (hash(car_name) % 100) / 100, 2)  # simulate 5-10 rating

            car_data.append({
                "Company": company,
                "Car Name": car_name,
                "Price": price,
                "Pros": pros,
                "Cons": cons,
                "Rating": rating
            })

    # Sort by rating descending
    car_data = sorted(car_data, key=lambda x: x["Rating"], reverse=True)
    return car_data

def save_to_csv(data, filename="csd_car_list.csv"):
    if not data:
        print("No data to save")
        return
    keys = data[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
    print(f"✅ Saved {len(data)} cars to '{filename}'")

if __name__ == "__main__":
    html = fetch_page(URL)
    if html:
        cars = parse_csd_table(html)
        save_to_csv(cars)
    else:
        print("Failed to fetch page")
