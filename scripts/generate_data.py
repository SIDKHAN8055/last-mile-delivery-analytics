
import random
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

random.seed(42)
np.random.seed(42)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

for folder in ["orders", "deliveries", "delivery_attempts", "delivery_partners"]:
    (RAW_DIR / folder).mkdir(parents=True, exist_ok=True)

NUMBER_OF_ORDERS = 10_000

CITIES = ["Lucknow", "Delhi", "Mumbai", "Bengaluru", "Hyderabad"]

START_DATE = "2025-11-01"
END_DATE = "2026-10-31"

# --------------------------------------------------
# 2. GENERATE DELIVERY PARTNERS
# --------------------------------------------------

partners = []

for city_index, city in enumerate(CITIES, start=1):
    for partner_number in range(1, 5):
        partners.append({
            "partner_id": f"P{city_index:02d}{partner_number:02d}",
            "partner_name": f"{city} Delivery Partner {partner_number}",
            "city": city
        })

partners_df = pd.DataFrame(partners)

# Create a city-to-partner lookup
city_partners = {
    city: partners_df.loc[
        partners_df["city"] == city, "partner_id"
    ].tolist()
    for city in CITIES
}

# --------------------------------------------------
# 3. GENERATE ORDERS
# --------------------------------------------------

order_dates = pd.date_range(START_DATE, END_DATE, freq="D")

orders = []

for i in range(1, NUMBER_OF_ORDERS + 1):
    orders.append({
        "order_id": f"O{i:06d}",
        "customer_id": f"C{random.randint(1, 3000):05d}",
        "order_date": random.choice(order_dates),
        "city": random.choice(CITIES),
        "order_value": round(random.uniform(199, 15000), 2)
    })

orders_df = pd.DataFrame(orders)

# --------------------------------------------------
# 4. GENERATE DELIVERIES AND ATTEMPTS
# --------------------------------------------------

deliveries = []
attempts = []

delivery_statuses = ["Delivered", "Failed", "In Transit"]
status_probabilities = [0.85, 0.10, 0.05]

failure_reasons = [
    "Customer unavailable",
    "Incorrect address",
    "Customer refused",
    "Phone not reachable",
    "Access restricted"
]

for _, order in orders_df.iterrows():

    delivery_id = f"D{len(deliveries) + 1:06d}"

    partner_id = random.choice(city_partners[order["city"]])

    status = random.choices(
        delivery_statuses,
        weights=status_probabilities,
        k=1
    )[0]

    dispatch_time = (
        pd.Timestamp(order["order_date"])
        + pd.Timedelta(hours=random.randint(8, 18))
    )

    if status == "In Transit":
        number_of_attempts = 1
    else:
        number_of_attempts = random.randint(1, 3)

    delivery_time = pd.NaT

    for attempt_number in range(1, number_of_attempts + 1):

        attempt_time = dispatch_time + pd.Timedelta(
            hours=random.randint(2, 24) * attempt_number
        )

        if status == "Delivered" and attempt_number == number_of_attempts:
            attempt_status = "Successful"
            failure_reason = None
            delivery_time = attempt_time

        elif status == "In Transit":
            attempt_status = "Pending"
            failure_reason = None

        else:
            attempt_status = "Failed"
            failure_reason = random.choice(failure_reasons)

        attempts.append({
            "attempt_id": f"A{len(attempts) + 1:07d}",
            "delivery_id": delivery_id,
            "attempt_number": attempt_number,
            "attempt_time": attempt_time,
            "attempt_status": attempt_status,
            "failure_reason": failure_reason
        })

    deliveries.append({
        "delivery_id": delivery_id,
        "order_id": order["order_id"],
        "partner_id": partner_id,
        "dispatch_time": dispatch_time,
        "delivery_time": delivery_time,
        "status": status
    })

deliveries_df = pd.DataFrame(deliveries)
attempts_df = pd.DataFrame(attempts)

# --------------------------------------------------
# 5. INTRODUCE CONTROLLED DATA-QUALITY ISSUES
# --------------------------------------------------

# Duplicate a few order records
orders_df = pd.concat(
    [orders_df, orders_df.sample(10, random_state=42)],
    ignore_index=True
)

# Missing city values
missing_city_indices = orders_df.sample(
    20, random_state=10
).index
orders_df.loc[missing_city_indices, "city"] = None

# Inconsistent city naming
inconsistent_indices = orders_df.sample(
    20, random_state=20
).index
orders_df.loc[inconsistent_indices, "city"] = "lucknow"

# Invalid delivery statuses
invalid_indices = deliveries_df.sample(
    10, random_state=30
).index
deliveries_df.loc[invalid_indices, "status"] = "Unknown"

# Missing delivery timestamps
missing_time_indices = deliveries_df.sample(
    20, random_state=40
).index
deliveries_df.loc[missing_time_indices, "delivery_time"] = pd.NaT

# Invalid attempt numbers
invalid_attempt_indices = attempts_df.sample(
    5, random_state=50
).index
attempts_df.loc[invalid_attempt_indices, "attempt_number"] = 0

# --------------------------------------------------
# 6. SAVE DATASETS AS CSV
# --------------------------------------------------

orders_df.to_csv(RAW_DIR / "orders" / "orders.csv", index=False)
deliveries_df.to_csv(RAW_DIR / "deliveries" / "deliveries.csv", index=False)
attempts_df.to_csv(
    RAW_DIR / "delivery_attempts" / "delivery_attempts.csv",
    index=False
)
partners_df.to_csv(
    RAW_DIR / "delivery_partners" / "delivery_partners.csv",
    index=False
)

# --------------------------------------------------
# 7. DISPLAY GENERATION SUMMARY
# --------------------------------------------------

print("\n======================================")
print("LAST-MILE DELIVERY DATA GENERATION")
print("======================================")

print(f"Orders: {len(orders_df):,}")
print(f"Deliveries: {len(deliveries_df):,}")
print(f"Delivery Attempts: {len(attempts_df):,}")
print(f"Delivery Partners: {len(partners_df):,}")

print("\nDelivery Status Distribution:")
print(deliveries_df["status"].value_counts())

print("\nCity Distribution:")
print(orders_df["city"].value_counts(dropna=False))

print("\nAll datasets saved successfully!")
print(f"Output location: {RAW_DIR}")
