from src.growth import yearly_growth
from src.trends import load_dublin_history

BEDROOMS = "Two bed"
YEARS_BACK = 5
TEST_YEARS = [2023, 2024, 2025]


def rents_by_year(history, bedrooms):
    """One row per area, one column per year."""
    df = history[history["Bedrooms"] == bedrooms]
    return df.pivot_table(index="Location", columns="Year", values="Rent")


def estimate(table, year, method):
    """Estimate rents for a year using only the years before it."""
    last = table[year - 1]
    growth = yearly_growth(table[year - 1 - YEARS_BACK], last, YEARS_BACK)
    if method == "dublin":
        growth = growth["Dublin"]
    return last * (1 + growth / 100)


def backtest(table, method):
    """Estimate past years, then return how wrong each estimate was (%)."""
    errors = []
    for year in TEST_YEARS:
        guess = estimate(table, year, method)
        error = ((guess - table[year]) / table[year] * 100).abs()
        errors.extend(error.dropna())
    return errors


if __name__ == "__main__":
    table = rents_by_year(load_dublin_history(), BEDROOMS)
    # Same areas for both methods, so the comparison is fair
    needed = range(min(TEST_YEARS) - 1 - YEARS_BACK, max(TEST_YEARS) + 1)
    complete = table.dropna(subset=list(needed))

    print(f"Backtest on {TEST_YEARS}, {len(complete)} areas:")
    results = {}
    for method in ["area", "dublin"]:
        errors = sorted(backtest(complete, method))
        average = sum(errors) / len(errors)
        within = errors[int(len(errors) * 0.8)]
        results[method] = (average, within)
        print(f"  {method:7} average error {average:.1f}%, 80% of errors under {within:.1f}%")

    best = min(results, key=lambda m: results[m][0])
    margin = results[best][1]
    print(f"Better method: {best}")
    print()

    result = table[[2025]].copy()
    result["2026 estimate"] = estimate(table, 2026, best)
    result["Low"] = result["2026 estimate"] * (1 - margin / 100)
    result["High"] = result["2026 estimate"] * (1 + margin / 100)
    result = result.dropna().round(0).sort_values("2026 estimate")

    print(f"{BEDROOMS} 2026 estimate, cheapest 10:")
    print(result.head(10))
    print()
    print("Dublin overall:")
    print(result[result.index == "Dublin"])
