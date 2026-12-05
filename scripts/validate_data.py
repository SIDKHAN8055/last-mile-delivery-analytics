
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# Load datasets
orders = pd.read_csv(RAW_DIR / "orders" / "orders.csv")
deliveries = pd.read_csv(RAW_DIR / "deliveries" / "deliveries.csv")
attempts = pd.read_csv(
    RAW_DIR / "delivery_attempts" / "delivery_attempts.csv"
)
partners = pd.read_csv(
    RAW_DIR / "delivery_partners" / "delivery_partners.csv"
)

print("\n========== DATA VALIDATION REPORT ==========\n")

# 1. Record counts
print("1. RECORD COUNTS")
print(f"Orders: {len(orders):,}")
print(f"Deliveries: {len(deliveries):,}")
print(f"Attempts: {len(attempts):,}")
print(f"Partners: {len(partners):,}")

# 2. Duplicate checks
print("\n2. DUPLICATE RECORD CHECKS")
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())
print("Duplicate delivery IDs:", deliveries["delivery_id"].duplicated().sum())
print("Duplicate attempt IDs:", attempts["attempt_id"].duplicated().sum())
print("Duplicate partner IDs:", partners["partner_id"].duplicated().sum())

# 3. Missing values
print("\n3. MISSING VALUE CHECKS")
print("\nOrders:")
print(orders.isnull().sum())

print("\nDeliveries:")
print(deliveries.isnull().sum())

print("\nAttempts:")
print(attempts.isnull().sum())

# 4. Invalid delivery statuses
print("\n4. DELIVERY STATUS CHECK")
valid_statuses = ["Delivered", "Failed", "In Transit"]

invalid_statuses = deliveries[
    ~deliveries["status"].isin(valid_statuses)
]

print("Invalid status records:", len(invalid_statuses))
print(invalid_statuses["status"].value_counts())

# 5. Invalid attempt numbers
print("\n5. ATTEMPT NUMBER CHECK")
invalid_attempts = attempts[attempts["attempt_number"] < 1]

print("Invalid attempt records:", len(invalid_attempts))

# 6. Referential integrity checks
print("\n6. REFERENTIAL INTEGRITY CHECKS")

orphan_deliveries = deliveries[
    ~deliveries["order_id"].isin(orders["order_id"])
]

orphan_attempts = attempts[
    ~attempts["delivery_id"].isin(deliveries["delivery_id"])
]

orphan_partners = deliveries[
    ~deliveries["partner_id"].isin(partners["partner_id"])
]

print("Deliveries without matching orders:", len(orphan_deliveries))
print("Attempts without matching deliveries:", len(orphan_attempts))
print("Deliveries without matching partners:", len(orphan_partners))

# 7. Delivery timestamp check
print("\n7. DELIVERY TIMESTAMP CHECK")

delivered_without_time = deliveries[
    (deliveries["status"] == "Delivered")
    & (deliveries["delivery_time"].isnull())
]

print("Delivered records without delivery time:",
      len(delivered_without_time))

print("\n========== VALIDATION COMPLETED ==========")
