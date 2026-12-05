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

# T+1 performance by market

settled = settled.copy()

settled["t1_on_time"] = (
    settled["settlement_date"] <= settled["target_t1_date"]
)

market_kpis = settled.groupby("market").agg(
    total_settled=("trade_id", "count"),
    t1_transactions=("t1_on_time", "sum"),
    t1_rate=("t1_on_time", "mean")
)

market_kpis["t1_rate"] = (
    market_kpis["t1_rate"] * 100
).round(2)

print("\n--- T+1 Performance by Market ---")
print(market_kpis)

# Monthly T+1 performance

settled["trade_timestamp"] = pd.to_datetime(
    settled["trade_timestamp"]
)

# Extract month
settled["month"] = (
    settled["trade_timestamp"].dt.to_period("M")
)

# Calculate monthly KPIs
monthly_kpis = settled.groupby("month").agg(
    total_settled=("trade_id", "count"),
    t1_transactions=("t1_on_time", "sum"),
    t1_rate=("t1_on_time", "mean")
)

monthly_kpis["t1_rate"] = (
    monthly_kpis["t1_rate"] * 100
).round(2)

print("\n--- Monthly T+1 Performance ---")
print(monthly_kpis)


# Root cause analysis

delay_analysis = late_t1["delay_reason"].value_counts().to_frame(
    name="total_delays"
)

# Calculate percentages
delay_analysis["percentage"] = (
    delay_analysis["total_delays"] / len(late_t1) * 100
).round(2)

print("\n--- Root Cause Analysis ---")
print(delay_analysis)