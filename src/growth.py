from src.trends import load_dublin_history

START_YEAR = 2020
END_YEAR = 2025
BEDROOMS = "Two bed"


def yearly_growth(start_rent, end_rent, years):
    """Average growth per year (%), also called CAGR."""
    return ((end_rent / start_rent) ** (1 / years) - 1) * 100


def growth_by_area(history, bedrooms, start_year, end_year):
    """One row per area: start rent, end rent and average growth per year."""
    df = history[history["Bedrooms"] == bedrooms]
    table = df.pivot_table(index="Location", columns="Year", values="Rent")
    table = table[[start_year, end_year]].dropna()
    table["Growth % per year"] = yearly_growth(
        table[start_year], table[end_year], end_year - start_year
    )
    return table.round(1).sort_values("Growth % per year", ascending=False)


if __name__ == "__main__":
    history = load_dublin_history()
    growth = growth_by_area(history, BEDROOMS, START_YEAR, END_YEAR)

    print(f"{BEDROOMS} rents, {START_YEAR} to {END_YEAR}: {len(growth)} areas")
    print()
    print("Fastest growing 10:")
    print(growth.head(10))
    print()
    print("Slowest growing 10:")
    print(growth.tail(10))
    print()
    print("Dublin overall:")
    print(growth[growth.index == "Dublin"])
