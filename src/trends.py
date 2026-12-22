import pandas as pd

RENT_FILE = "data/rtb_rents.csv"

pd.set_option("display.width", 200)


def load_dublin_history():
    """Load Dublin rents for every year: one row per year, area and bedroom group."""
    df = pd.read_csv(RENT_FILE, low_memory=False)
    df = df[["Year", "Number of Bedrooms", "Property Type", "Location", "VALUE"]]
    df = df[
        (df["Location"].str.contains("Dublin"))
        & (df["Property Type"] == "All property types")
    ]
    df = df.dropna(subset=["VALUE"])
    df["Location"] = df["Location"].str.replace(" ,", ",")
    df = df.rename(columns={"Number of Bedrooms": "Bedrooms", "VALUE": "Rent"})
    return df[["Year", "Location", "Bedrooms", "Rent"]]


if __name__ == "__main__":
    history = load_dublin_history()

    # Dublin as a whole (county average), main bedroom groups
    bedrooms = ["One bed", "Two bed", "Three bed"]
    dublin = history[(history["Location"] == "Dublin") & (history["Bedrooms"].isin(bedrooms))]

    table = dublin.pivot_table(index="Year", columns="Bedrooms", values="Rent")
    table = table[bedrooms].round(0)

    print("Dublin average monthly rent, all property types (EUR):")
    print(table)
    print()
    print("Change from the year before (%):")
    print((table.pct_change() * 100).round(1))
