from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

rng = np.random.default_rng(42)
n = 1000

# Synthetic business sales
products = {
    "Laptop": "Electronics",
    "Mobile": "Electronics",
    "Tablet": "Electronics",
    "Chair": "Furniture",
    "Desk": "Furniture",
    "Sofa": "Furniture"
}

product = rng.choice(list(products), n)
quantity = rng.integers(1, 10, n)
price = rng.integers(500, 15000, n)

sales = pd.DataFrame({
    "order_id": [f"ORD-{i:05d}" for i in range(1, n + 1)],
    "customer_id": rng.integers(1, 301, n),
    "date": pd.Timestamp("2024-01-01") + pd.to_timedelta(
        rng.integers(0, 366, n), unit="D"
    ),
    "city": rng.choice([
        "Mumbai", "Delhi", "Bengaluru",
        "Pune", "Chennai", "Hyderabad"
    ], n),
    "product": product,
    "category": [products[p] for p in product],
    "quantity": quantity,
    "unit_price": price,
    "amount": quantity * price
})

sales.to_csv(DATA / "sales.csv", index=False)

# Synthetic retail orders
retail = pd.DataFrame({
    "Order ID": sales["order_id"],
    "Order Date": sales["date"].dt.strftime("%d/%m/%Y"),
    "City": sales["city"],
    "Category": sales["category"],
    "Product Name": sales["product"],
    "Region": rng.choice(["North", "South", "East", "West"], n),
    "Segment": rng.choice([
        "Consumer", "Corporate", "Home Office"
    ], n),
    "Sales": sales["amount"],
    "Quantity": sales["quantity"],
    "Profit": (sales["amount"] * rng.uniform(0.05, 0.25, n)).round(2)
})

retail.to_csv(DATA / "retail_orders.csv", index=False)

# Synthetic air quality
locations = {
    "Mumbai": "Maharashtra",
    "Pune": "Maharashtra",
    "Bengaluru": "Karnataka",
    "Chennai": "Tamil Nadu",
    "Hyderabad": "Telangana",
    "Delhi": "Delhi"
}

cities = rng.choice(list(locations), n)
average = rng.uniform(10, 250, n).round(2)

air = pd.DataFrame({
    "country": "India",
    "state": [locations[c] for c in cities],
    "city": cities,
    "station": rng.choice(["Station A", "Station B", "Station C"], n),
    "pollutant_id": rng.choice([
        "PM2.5", "PM10", "NO2", "SO2", "CO", "OZONE"
    ], n),
    "pollutant_min": (average * 0.6).round(2),
    "pollutant_max": (average * 1.4).round(2),
    "pollutant_avg": average
})

air.to_csv(DATA / "indian_air_quality.csv", index=False)

for name, df in [
    ("Business sales", sales),
    ("Retail orders", retail),
    ("Air quality", air)
]:
    print(f"{name}: {df.shape[0]} rows x {df.shape[1]} columns")

print("All synthetic datasets generated successfully.")
