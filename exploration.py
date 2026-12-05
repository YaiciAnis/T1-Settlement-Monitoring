import pandas as pd

df = pd.read_csv("transactions_T1.csv", sep=";")

print(df.head())
print(df.shape)
print(df.info())

print("\n--- Valeurs manquantes ---")
print(df.isnull().sum())

print("\n--- Doublons ---")
print(df.duplicated().sum())

print("\n--- Statuts des transactions ---")
print(df["status"].value_counts())

print("\n--- Motifs de retard ---")
print(df["delay_reason"].value_counts(dropna=False))