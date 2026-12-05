import pandas as pd

df = pd.read_csv("transactions_cleaned.csv", sep=";")

# Convert timestamps
date_columns = [
    "trade_timestamp",
    "confirmation_timestamp",
    "instruction_timestamp"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col])

# Confirmation time in minutes
df["confirmation_time_min"] = (
    df["confirmation_timestamp"] - df["trade_timestamp"]
).dt.total_seconds() / 60

# Instruction time in minutes
df["instruction_time_min"] = (
    df["instruction_timestamp"] - df["confirmation_timestamp"]
).dt.total_seconds() / 60

# Total processing time in minutes
df["total_processing_time_min"] = (
    df["instruction_timestamp"] - df["trade_timestamp"]
).dt.total_seconds() / 60

# Display results
print(df[[
    "trade_id",
    "confirmation_time_min",
    "instruction_time_min",
    "total_processing_time_min"
]].head(10))

# Descriptive statistics
print(df[[
    "confirmation_time_min",
    "instruction_time_min",
    "total_processing_time_min"
]].describe())


# Identify the 10 slowest transactions

print("\n--- Top 10 Slowest Transactions ---")

print(df.nlargest(10, "total_processing_time_min")[[
    "trade_id",
    "market",
    "confirmation_time_min",
    "instruction_time_min",
    "total_processing_time_min",
    "delay_reason"
]].to_string(index=False))


# Export enriched dataset

df.to_csv("transactions_enriched.csv", index=False, sep=";")

print("\nEnriched dataset successfully exported.")


# Export enriched dataset
df.to_csv("transactions_enriched.csv", index=False, sep=";")

print("\nEnriched dataset successfully exported.")
