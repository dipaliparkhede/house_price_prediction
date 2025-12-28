import pandas as pd
import json
import time
from geopy.geocoders import Nominatim

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("Pune_120_Locations_30000.csv")

# Standardize column name
df.columns = df.columns.str.lower()

# Get unique locations
locations = sorted(df["site_location"].unique())

# -----------------------------
# Initialize geocoder
# -----------------------------
geolocator = Nominatim(user_agent="pune_house_price_project")

location_data = []

for loc in locations:
    try:
        query = f"{loc}, Pune, Maharashtra, India"
        geo = geolocator.geocode(query, timeout=10)

        if geo:
            location_data.append({
                "name": loc,
                "lat": geo.latitude,
                "lng": geo.longitude
            })
            print(f"✔ {loc}")
        else:
            print(f"❌ Not found: {loc}")

        time.sleep(1)  # IMPORTANT: respect API limits

    except Exception as e:
        print(f"⚠ Error for {loc}: {e}")

# -----------------------------
# Save JSON
# -----------------------------
with open("locations.json", "w", encoding="utf-8") as f:
    json.dump(location_data, f, indent=2)

print("\n🎯 locations.json generated successfully!")
print("Total locations:", len(location_data))
