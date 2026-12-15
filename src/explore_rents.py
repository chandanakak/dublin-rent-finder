import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
pd.set_option("display.max_rows", 200)

df = pd.read_csv("data/rtb_rents.csv", low_memory=False)
df = df[["Year", "Number of Bedrooms", "Property Type", "Location", "VALUE"]]

# Filter: Dublin, 2025, all property types
dublin_2025 = df[
    (df["Location"].str.contains("Dublin"))
    & (df["Year"] == 2025)
    & (df["Property Type"] == "All property types")
]

# Keep the clear bedroom groups only
bedrooms = ["One bed", "Two bed", "Three bed", "Four plus bed", "All bedrooms"]
dublin_2025 = dublin_2025[dublin_2025["Number of Bedrooms"].isin(bedrooms)]

# Reshape: one row per area, one column per bedroom group
table = dublin_2025.pivot_table(
    index="Location",
    columns="Number of Bedrooms",
    values="VALUE",
)
table = table[bedrooms].round(0)

print(table)
print()
print("Areas with 2025 data:", len(table))
print()
print("Missing values per bedroom group:")
print(table.isna().sum())
