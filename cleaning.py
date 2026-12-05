import pandas as pd

df = pd.read_csv("transactions_T1.csv", sep=";")

# 1. Supprimer les doublons
df = df.drop_duplicates()

# 2. Traiter les motifs de retard manquants
df["delay_reason"] = df["delay_reason"].fillna("Not reported")

# 3. Convertir les dates
date_columns = [
    "trade_timestamp",
    "confirmation_timestamp",
    "instruction_timestamp",
    "target_t1_date",
    "target_t2_date",
    "settlement_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col])

# 4. Vérifier les résultats
print("Dimensions :", df.shape)
print("Doublons :", df.duplicated().sum())
print("\nValeurs manquantes :")
print(df.isnull().sum())
print("\nTypes des colonnes :")
print(df.dtypes)

# 5. Contrôle de cohérence métier

print("\n--- Contrôle de cohérence ---")

# Identifiants dupliqués
print("Identifiants dupliqués :",
      df["trade_id"].duplicated().sum())

# Confirmation avant la transaction
print("Confirmations incohérentes :",
      (df["confirmation_timestamp"] < df["trade_timestamp"]).sum())

# Instruction avant la confirmation
print("Instructions incohérentes :",
      (df["instruction_timestamp"] < df["confirmation_timestamp"]).sum())

# Règlement avant la date d'instruction
print("Règlements incohérents :",
      (df["settlement_date"] < df["instruction_timestamp"].dt.normalize()).sum())

# Transaction réglée sans date de règlement
print("Settled sans date :",
      ((df["status"] == "Settled") &
       df["settlement_date"].isna()).sum())

# Transaction en attente avec une date de règlement
print("Pending avec date :",
      ((df["status"] == "Pending") &
       df["settlement_date"].notna()).sum())

# Montants invalides
print("Montants invalides :",
      (df["amount"] <= 0).sum())


# Export cleaned data
df.to_csv("transactions_cleaned.csv", index=False, sep=";")

print("Cleaned dataset successfully exported.")