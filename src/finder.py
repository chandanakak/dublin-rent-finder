from src.salary import ask_salary, ask_yes_no, calculate_take_home, print_summary
from src.rents import load_dublin_rents, affordable_areas

BEDROOM_CHOICES = {
    "1": "One bed",
    "2": "Two bed",
    "3": "Three bed",
    "4": "Four plus bed",
}


def ask_bedrooms():
    """Ask how many bedrooms until the user types 1, 2, 3 or 4."""
    while True:
        answer = input("How many bedrooms? (1, 2, 3 or 4): ").strip()
        if answer in BEDROOM_CHOICES:
            return BEDROOM_CHOICES[answer]
        print("Please type 1, 2, 3 or 4.")


if __name__ == "__main__":
    salary = ask_salary()
    in_myfuturefund = ask_yes_no("Are you in MyFutureFund (auto-enrolment pension)?")
    bedrooms = ask_bedrooms()

    result = calculate_take_home(salary, in_myfuturefund)
    print_summary(result)

    rents = load_dublin_rents()
    max_rent = result["rent_high"]
    areas = affordable_areas(rents, max_rent, bedrooms)

    print(f"\n--- {bedrooms} areas within €{max_rent:,.0f} a month ---")
    if len(areas) == 0:
        print("No Dublin area fits this budget.")
        print("The 5 cheapest areas are:")
        cheapest = rents[rents["Bedrooms"] == bedrooms].sort_values("Rent").head(5)
        for _, row in cheapest.iterrows():
            print(f"  {row['Location']:<35} €{row['Rent']:,.0f}")
    else:
        for _, row in areas.iterrows():
            print(f"  {row['Location']:<35} €{row['Rent']:,.0f}")
        print(f"\n{len(areas)} {'area' if len(areas) == 1 else 'areas'} found.")
