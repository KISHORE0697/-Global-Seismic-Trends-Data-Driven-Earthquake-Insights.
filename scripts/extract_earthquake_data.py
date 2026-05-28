import requests
import pandas as pd
from datetime import datetime, date
from dateutil.relativedelta import relativedelta

url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

save_path = r"C:\Users\user\Desktop\python project\NEW BATCH 2026\Global_Seismic_Trends_Project\raw data\earthquake_raw_full.csv"

all_records = []

today = date.today()
start_date = today - relativedelta(years=5)
end_date = today

current_start = start_date

while current_start < end_date:
    current_end = current_start + relativedelta(months=1)

    if current_end > end_date:
        current_end = end_date

    print(f"Fetching data from {current_start} to {current_end}")

    params = {
        "format": "geojson",
        "starttime": current_start.isoformat(),
        "endtime": current_end.isoformat(),
        "minmagnitude": 3,
        "eventtype": "earthquake"
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        for earthquake in data.get("features", []):
            props = earthquake.get("properties", {})
            geometry = earthquake.get("geometry", {})
            coords = geometry.get("coordinates", [None, None, None])

            record = {
                "id": earthquake.get("id"),
                "time": props.get("time"),
                "updated": props.get("updated"),
                "latitude": coords[1],
                "longitude": coords[0],
                "depth_km": coords[2],
                "mag": props.get("mag"),
                "magType": props.get("magType"),
                "place": props.get("place"),
                "status": props.get("status"),
                "tsunami": props.get("tsunami"),
                "sig": props.get("sig"),
                "net": props.get("net"),
                "nst": props.get("nst"),
                "dmin": props.get("dmin"),
                "rms": props.get("rms"),
                "gap": props.get("gap"),
                "magError": props.get("magError"),
                "depthError": props.get("depthError"),
                "magNst": props.get("magNst"),
                "locationSource": props.get("locationSource"),
                "magSource": props.get("magSource"),
                "types": props.get("types"),
                "ids": props.get("ids"),
                "sources": props.get("sources"),
                "type": props.get("type"),
                "alert": props.get("alert")
            }

            all_records.append(record)

    except requests.exceptions.RequestException as e:
        print(f"Failed for {current_start} to {current_end}: {e}")

    current_start = current_end

print("Creating DataFrame...")

df = pd.DataFrame(all_records)

df.drop_duplicates(subset="id", inplace=True)

print("Dataset shape:", df.shape)
print(df.head())
print(df.info())

df.to_csv(save_path, index=False, encoding="utf-8-sig")

print("Raw earthquake data saved successfully")
print("Saved path:", save_path)