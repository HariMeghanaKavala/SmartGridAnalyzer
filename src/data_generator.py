import pandas as pd
import numpy as np
import json
import os
from datetime import datetime, timedelta
import random

CSV_DIR = 'data/csv/'
JSON_DIR = 'data/json/'

# Ensure directories exist
os.makedirs(CSV_DIR, exist_ok=True)
os.makedirs(JSON_DIR, exist_ok=True)

def generate_data():
    """
    Generate sample electricity consumption CSVs for districts in multiple cities,
    along with JSON metadata including thresholds and critical hours.
    """
    cities = ['City_A', 'City_B']
    start_date = datetime(2025, 9, 10)

    for city in cities:
        for day_offset in range(2):  # Generate data for 2 days
            current_date = (start_date + timedelta(days=day_offset)).strftime('%Y-%m-%d')
            critical_hours = random.sample(['18:00', '19:00', '20:00', '21:00'], 2)

            city_metadata = {
                "city": city,
                "date": current_date,
                "districts": [],
                "critical_hours": critical_hours
            }

            for district_num in range(1, 4):  # 3 districts per city
                district_id = f"{district_num:03d}"
                records = []

                for household_num in range(1, 11):  # 10 households
                    household_id = f"H{household_num:03d}"
                    for hour in range(24):
                        timestamp = (start_date + timedelta(days=day_offset, hours=hour)).strftime('%Y-%m-%d %H:00')
                        # Random consumption with 5% chance of NaN
                        consumption = round(np.random.uniform(0.5, 3.0), 2) if random.random() > 0.05 else np.nan
                        records.append({
                            "household_id": household_id,
                            "timestamp": timestamp,
                            "consumption_kwh": consumption
                        })

                # Save CSV file
                csv_filename = f"{city}_{district_id}_{current_date}.csv"
                pd.DataFrame(records).to_csv(os.path.join(CSV_DIR, csv_filename), index=False)

                # District metadata
                threshold = round(np.random.uniform(1.0, 2.0), 2) if random.random() > 0.1 else None
                city_metadata["districts"].append({
                    "district_id": district_id,
                    "threshold": threshold
                })

            # Save JSON file
            json_filename = f"{city}_{current_date}.json"
            with open(os.path.join(JSON_DIR, json_filename), 'w') as f:
                json.dump(city_metadata, f, indent=4)

if __name__ == '__main__':
    generate_data()
