import pandas as pd

df = pd.read_csv("transactions_enriched.csv", sep=";")

# Convert settlement dates
date_columns = [
    "target_t1_date",
    "target_t2_date",
    "settlement_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col])

# Total transactions
total = len(df)

# Settled and pending transactions
settled = df[df["status"] == "Settled"]
pending = df[df["status"] == "Pending"]

# Transactions settled within T+1
t1 = settled[
    settled["settlement_date"] <= settled["target_t1_date"]
]

# Transactions settled within T+2
t2 = settled[
    settled["settlement_date"] <= settled["target_t2_date"]
]

# Transactions settled after T+1
late_t1 = settled[
    settled["settlement_date"] > settled["target_t1_date"]
]

# Calculate KPIs
t1_rate = len(t1) / len(settled) * 100
t2_rate = len(t2) / len(settled) * 100
late_t1_rate = len(late_t1) / len(settled) * 100

# Display KPIs
print("--- Settlement KPIs ---")

print("Total transactions:", total)
print("Settled transactions:", len(settled))
print("Pending transactions:", len(pending))
print("T+1 readiness rate:", round(t1_rate, 2), "%")
print("T+2 settlement rate:", round(t2_rate, 2), "%")
print("T+1 delay rate:", round(late_t1_rate, 2), "%")