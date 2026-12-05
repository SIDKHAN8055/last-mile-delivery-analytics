
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
QUARANTINE_DIR = PROJECT_ROOT / "data" / "quarantine"

# Create output folders
for folder in [
    "orders",
    "deliveries",
    "delivery_attempts",
    "delivery_partners"
]:
    (PROCESSED_DIR / folder).mkdir(parents=True, exist_ok=True)

QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. LOAD RAW DATA
# --------------------------------------------------

orders = pd.read_csv(RAW_DIR / "orders" / "orders.csv")
deliveries = pd.read_csv(RAW_DIR / "deliveries" / "deliveries.csv")
attempts = pd.read_csv(
    RAW_DIR / "delivery_attempts" / "delivery_attempts.csv"
)
partners = pd.read_csv(
    RAW_DIR / "delivery_partners" / "delivery_partners.csv"
)

print("\n========== DATA CLEANING PIPELINE ==========\n")



# --------------------------------------------------
# 3. CLEAN ORDERS
# --------------------------------------------------

print("STEP 1: Cleaning orders")

# Identify duplicate orders before removing them
duplicate_orders = orders[
    orders.duplicated(subset=["order_id"], keep="first")
].copy()

duplicate_orders["quarantine_reason"] = "Duplicate order ID"

# Save duplicate records separately
duplicate_orders.to_csv(
    QUARANTINE_DIR / "duplicate_orders.csv",
    index=False
)

# Remove duplicates, keeping the first occurrence
orders = orders.drop_duplicates(
    subset=["order_id"],
    keep="first"
).copy()

# Standardize city names
orders["city"] = orders["city"].str.strip().str.title()

# Identify orders with missing city
invalid_orders = orders[orders["city"].isna()].copy()
invalid_orders["quarantine_reason"] = "Missing city"

clean_orders = orders[orders["city"].notna()].copy()

# Save invalid orders
invalid_orders.to_csv(
    QUARANTINE_DIR / "invalid_orders.csv",
    index=False
)

print("Duplicate orders quarantined:", len(duplicate_orders))
print("Clean orders:", len(clean_orders))
print("Invalid orders quarantined:", len(invalid_orders))


# --------------------------------------------------
# 4. CLEAN DELIVERIES
# --------------------------------------------------

print("\nSTEP 2: Cleaning deliveries")

valid_statuses = ["Delivered", "Failed", "In Transit"]

# Identify invalid delivery records
invalid_status = ~deliveries["status"].isin(valid_statuses)

missing_delivered_time = (
    (deliveries["status"] == "Delivered")
    & (deliveries["delivery_time"].isna())
)

missing_order = ~deliveries["order_id"].isin(
    clean_orders["order_id"]
)

missing_partner = ~deliveries["partner_id"].isin(
    partners["partner_id"]
)

# Build quarantine reasons
delivery_reasons = []

for index, row in deliveries.iterrows():
    reasons = []

    if invalid_status.loc[index]:
        reasons.append("Invalid delivery status")

    if missing_delivered_time.loc[index]:
        reasons.append("Delivered record missing delivery time")

    if missing_order.loc[index]:
        reasons.append("Order missing or quarantined")

    if missing_partner.loc[index]:
        reasons.append("Partner ID not found")

    delivery_reasons.append("; ".join(reasons))

deliveries["quarantine_reason"] = delivery_reasons

invalid_deliveries = deliveries[
    deliveries["quarantine_reason"] != ""
].copy()

clean_deliveries = deliveries[
    deliveries["quarantine_reason"] == ""
].copy()

# Save quarantined deliveries
invalid_deliveries.to_csv(
    QUARANTINE_DIR / "invalid_deliveries.csv",
    index=False
)

clean_deliveries = clean_deliveries.drop(
    columns=["quarantine_reason"]
)

print("Clean deliveries:", len(clean_deliveries))
print("Quarantined deliveries:", len(invalid_deliveries))


# --------------------------------------------------
# 5. CLEAN DELIVERY ATTEMPTS
# --------------------------------------------------

print("\nSTEP 3: Cleaning delivery attempts")

invalid_attempt_number = attempts["attempt_number"] < 1

# Attempts belonging to deliveries that were quarantined
invalid_delivery_reference = ~attempts["delivery_id"].isin(
    clean_deliveries["delivery_id"]
)

attempt_reasons = []

for index, row in attempts.iterrows():
    reasons = []

    if invalid_attempt_number.loc[index]:
        reasons.append("Invalid attempt number")

    if invalid_delivery_reference.loc[index]:
        reasons.append("Delivery missing or quarantined")

    attempt_reasons.append("; ".join(reasons))

attempts["quarantine_reason"] = attempt_reasons

invalid_attempts = attempts[
    attempts["quarantine_reason"] != ""
].copy()

clean_attempts = attempts[
    attempts["quarantine_reason"] == ""
].copy()

# Save quarantined attempts
invalid_attempts.to_csv(
    QUARANTINE_DIR / "invalid_delivery_attempts.csv",
    index=False
)

clean_attempts = clean_attempts.drop(
    columns=["quarantine_reason"]
)

print("Clean attempts:", len(clean_attempts))
print("Quarantined attempts:", len(invalid_attempts))


# --------------------------------------------------
# 6. CLEAN DELIVERY PARTNERS
# --------------------------------------------------

print("\nSTEP 4: Cleaning delivery partners")

clean_partners = partners.drop_duplicates(
    subset=["partner_id"],
    keep="first"
).copy()

print("Clean partners:", len(clean_partners))


# --------------------------------------------------
# 7. SAVE PROCESSED DATA
# --------------------------------------------------

print("\nSTEP 5: Saving processed datasets")

clean_orders.to_csv(
    PROCESSED_DIR / "orders" / "orders.csv",
    index=False
)

clean_deliveries.to_csv(
    PROCESSED_DIR / "deliveries" / "deliveries.csv",
    index=False
)

clean_attempts.to_csv(
    PROCESSED_DIR / "delivery_attempts" / "delivery_attempts.csv",
    index=False
)

clean_partners.to_csv(
    PROCESSED_DIR / "delivery_partners" / "delivery_partners.csv",
    index=False
)


# --------------------------------------------------
# 8. FINAL SUMMARY
# --------------------------------------------------

print("\n========== CLEANING SUMMARY ==========\n")

print(f"Orders processed: {len(clean_orders):,}")
print(f"Orders quarantined: {len(invalid_orders):,}")

print(f"Deliveries processed: {len(clean_deliveries):,}")
print(f"Deliveries quarantined: {len(invalid_deliveries):,}")

print(f"Attempts processed: {len(clean_attempts):,}")
print(f"Attempts quarantined: {len(invalid_attempts):,}")

print(f"Partners processed: {len(clean_partners):,}")

print("\nProcessed data location:", PROCESSED_DIR)
print("Quarantine location:", QUARANTINE_DIR)

print("\nDATA CLEANING PIPELINE COMPLETED SUCCESSFULLY!")
