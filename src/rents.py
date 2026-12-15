import pandas as pd

RENT_FILE = "data/rtb_rents.csv"
LATEST_YEAR = 2025


def load_dublin_rents():
    """Load 2025 Dublin rents: one row per area and bedroom group."""
    df = pd.read_csv(RENT_FILE, low_memory=False)
    df = df[["Year", "Number of Bedrooms", "Property Type", "Location", "VALUE"]]

    # Dublin, latest year, all property types
    df = df[
        (df["Location"].str.contains("Dublin"))
        & (df["Year"] == LATEST_YEAR)
        & (df["Property Type"] == "All property types")
    ]

    # Cleaning
    df = df.dropna(subset=["VALUE"])                              # remove missing rents
    df = df[df["Location"] != "Dublin"]                           # county average, not an area
    df["Location"] = df["Location"].str.replace(" ,", ",")       # "Kilmainham , Dublin 8" fix

    # Simpler column names
    df = df.rename(columns={"Number of Bedrooms": "Bedrooms", "VALUE": "Rent"})
    return df[["Location", "Bedrooms", "Rent"]]


def affordable_areas(rents, max_rent, bedrooms):
    """Return areas where the average rent is at or below max_rent."""
    matches = rents[(rents["Bedrooms"] == bedrooms) & (rents["Rent"] <= max_rent)]
    return matches.sort_values("Rent")


# Quick test: runs only when this file is run directly
if __name__ == "__main__":
    rents = load_dublin_rents()
    print("Dublin areas with 2025 rents:", rents["Location"].nunique())
    print()
    print("One-bed areas for a budget of €1,401:")
    print(affordable_areas(rents, 1401, "One bed").to_string(index=False))