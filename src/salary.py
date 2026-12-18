from config.tax_rates import (
    STANDARD_RATE,
    HIGHER_RATE,
    STANDARD_BAND,
    TAX_CREDITS,
    USC_EXEMPT_LIMIT,
    USC_BANDS,
    PRSI_RATE,
    PRSI_WEEKLY_THRESHOLD,
    MYFUTUREFUND_RATE,
    MYFUTUREFUND_CAP,
)

# Rent rule: spend 30% to 35% of take-home pay on rent
RENT_LOW = 0.30
RENT_HIGH = 0.35

# Ask the user to confirm salaries above this amount (catches typos)
HIGH_SALARY_CHECK = 250000


# --- Questions for the user ---

def ask_yes_no(question):
    """Ask a yes/no question until the user types yes or no."""
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please type yes or no.")


def ask_salary():
    """Ask for a yearly salary until a valid number is entered."""
    while True:
        text = input("Enter your yearly salary (€): ").replace(",", "")
        try:
            salary = float(text)
        except ValueError:
            print("Please enter a number, for example 35000 or 35,000.")
            continue
        if salary <= 0:
            print("Salary must be more than €0.")
            continue
        if salary > HIGH_SALARY_CHECK:
            if not ask_yes_no(f"You entered €{salary:,.2f}. Is that correct?"):
                continue
        return salary


# --- Calculations ---

def calculate_income_tax(salary):
    if salary <= STANDARD_BAND:
        gross_tax = salary * STANDARD_RATE
    else:
        gross_tax = STANDARD_BAND * STANDARD_RATE + (salary - STANDARD_BAND) * HIGHER_RATE
    return max(gross_tax - TAX_CREDITS, 0)


def calculate_usc(salary):
    if salary <= USC_EXEMPT_LIMIT:
        return 0
    usc = 0
    previous_limit = 0
    for limit, rate in USC_BANDS:
        if salary > limit:
            usc = usc + (limit - previous_limit) * rate
        else:
            usc = usc + (salary - previous_limit) * rate
            break
        previous_limit = limit
    return usc


def calculate_prsi(salary):
    if salary / 52 > PRSI_WEEKLY_THRESHOLD:
        return salary * PRSI_RATE
    return 0


def calculate_myfuturefund(salary, in_myfuturefund):
    if in_myfuturefund:
        return min(salary, MYFUTUREFUND_CAP) * MYFUTUREFUND_RATE
    return 0


def calculate_take_home(salary, in_myfuturefund):
    """Return every deduction, take-home pay and the safe rent range."""
    income_tax = calculate_income_tax(salary)
    usc = calculate_usc(salary)
    prsi = calculate_prsi(salary)
    myfuturefund = calculate_myfuturefund(salary, in_myfuturefund)
    take_home = salary - income_tax - usc - prsi - myfuturefund
    monthly_take_home = take_home / 12
    return {
        "salary": salary,
        "income_tax": income_tax,
        "usc": usc,
        "prsi": prsi,
        "myfuturefund": myfuturefund,
        "take_home": take_home,
        "monthly_take_home": monthly_take_home,
        "rent_low": monthly_take_home * RENT_LOW,
        "rent_high": monthly_take_home * RENT_HIGH,
    }


def print_summary(result):
    print("\n--- Yearly ---")
    print(f"Gross salary:   €{result['salary']:,.2f}")
    print(f"Income tax:     €{result['income_tax']:,.2f}")
    print(f"USC:            €{result['usc']:,.2f}")
    print(f"PRSI:           €{result['prsi']:,.2f}")
    print(f"MyFutureFund:   €{result['myfuturefund']:,.2f}")
    print(f"Take-home pay:  €{result['take_home']:,.2f}")
    print("\n--- Monthly ---")
    print(f"Take-home pay:  €{result['monthly_take_home']:,.2f}")
    print(f"Safe rent:      €{result['rent_low']:,.0f} to €{result['rent_high']:,.0f}")


if __name__ == "__main__":
    salary = ask_salary()
    in_myfuturefund = ask_yes_no("Are you in MyFutureFund (auto-enrolment pension)?")
    result = calculate_take_home(salary, in_myfuturefund)
    print_summary(result)