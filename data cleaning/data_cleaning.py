from pathlib import Path

import pandas as pd

script_dir = Path(__file__).resolve().parent
df = pd.read_csv(script_dir / "data.csv")

before = [len(df), df.isna().sum().sum(),
df.duplicated().sum()]

df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()

df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df.drop_duplicates()

df = df.dropna(subset=["id", "name", "date"])
df["salary"] = df["salary"].fillna(df["salary"].median())
df["city"] = df["city"].fillna(df["city"].mode()[0])

df["city"] = df["city"].astype("category")

Q1 = df["salary"].quantile(0.25)
Q3 = df["salary"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["salary"] < lower) |
(df["salary"] > upper)]

print("Outliers detected:", len(outliers))


df["salary_outlier"] = (
(df["salary"] < lower) |
(df["salary"] > upper)
)


after = [len(df), df.isna().sum().sum(),
df.duplicated().sum()]

summary = pd.DataFrame({
"Metric": ["Rows", "Missing values", "Duplicates"],
"Before": before,
"After": after
})

print(summary.to_string(index=False))

# Save cleaned data
df.to_csv(script_dir / "clean_data.csv", index=False)

print("Cleaned data saved successfully")