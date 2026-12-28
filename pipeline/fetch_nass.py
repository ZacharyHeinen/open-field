import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("NASS_API_KEY")
BASE_URL = "https://quickstats.nass.usda.gov/api/api_GET/"
OUTPUT_PATH = Path(__file__).parent.parent / "web" / "public" / "data" / "nass_slaughter.json"

def fetch_slaughter(commodity: str, year_min: int = 2020) -> list[dict]:
    params = {
        "key": API_KEY,
        "source_desc": "SURVEY",
        "sector_desc": "ANIMALS & PRODUCTS",
        "commodity_desc": commodity,
        "statisticcat_desc": "SLAUGHTERED",
        "unit_desc": "HEAD",
        "agg_level_desc": "NATIONAL",
        "freq_desc": "ANNUAL",  # Switch to "MONTHLY" for higher resolution
        "year__GE": year_min,
        "format": "JSON",
    }
    resp = requests.get(BASE_URL, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json().get("data", [])

def main():
    if not API_KEY:
        raise ValueError("Set NASS_API_KEY env var")

    commodities = ["CATTLE", "HOGS", "CHICKENS", "TURKEYS"]
    results = {}

    for item in commodities:
        raw = fetch_slaughter(item)
        # Keep only fields needed by frontend
        cleaned = [
            {
                "year": row["year"],
                "class": row.get("class_desc"),
                "head": int(row["Value"].replace(",", ""))
                if row["Value"].replace(",", "").isdigit()
                else None,
                "source_desc": row["short_desc"],
            }
            for row in raw
        ]
        results[item.lower()] = cleaned

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(results, indent=2))
    print(f"Saved cleaned NASS data to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()