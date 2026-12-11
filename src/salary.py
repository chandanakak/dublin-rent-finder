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

# --- Get salary from the user ---
while True:
    salary_text = input("Enter your yearly salary (€): ")
    salary_text = salary_text.replace(",", "")
    try:
        salary = float(salary_text)
    except ValueError:
        print("Please enter a number, for example 35000 or 35,000.")
        continue

    if salary <= 0:
        print("Salary must be more than €0.")
        continue

    if salary > HIGH_SALARY_CHECK:
        confirm = input(f"You entered €{salary:,.2f}. Is that correct? (yes/no): ")
        confirm = confirm.strip().lower()
        if confirm not in ("yes", "y"):
            continue

    break

# --- Ask about MyFutureFund ---
while True:
    answer = input("Are you in MyFutureFund (auto-enrolment pension)? (yes/no): ")
    answer = answer.strip().lower()
    if answer in ("yes", "y"):
        in_myfuturefund = True
        break
    elif answer in ("no", "n"):
        in_myfuturefund = False
        break
    else:
        print("Please type yes or no.")

# --- Income tax ---
if salary <= STANDARD_BAND:
    gross_tax = salary * STANDARD_RATE
else:
    gross_tax = STANDARD_BAND * STANDARD_RATE + (salary - STANDARD_BAND) * HIGHER_RATE

income_tax = gross_tax - TAX_CREDITS
if income_tax < 0:
    income_tax = 0

# --- USC ---
usc = 0
if salary > USC_EXEMPT_LIMIT:
    previous_limit = 0
    for limit, rate in USC_BANDS:
        if salary > limit:
            usc = usc + (limit - previous_limit) * rate
        else:
            usc = usc + (salary - previous_limit) * rate
            break
        previous_limit = limit

# --- PRSI ---
weekly_pay = salary / 52
if weekly_pay > PRSI_WEEKLY_THRESHOLD:
    prsi = salary * PRSI_RATE
else:
    prsi = 0

# --- MyFutureFund ---
if in_myfuturefund:
    myfuturefund = min(salary, MYFUTUREFUND_CAP) * MYFUTUREFUND_RATE
else:
    myfuturefund = 0

# --- Take-home pay and rent ---
take_home = salary - income_tax - usc - prsi - myfuturefund
monthly_take_home = take_home / 12
rent_low = monthly_take_home * RENT_LOW
rent_high = monthly_take_home * RENT_HIGH

# --- Results ---
print("\n--- Yearly ---")
print(f"Gross salary:   €{salary:,.2f}")
print(f"Income tax:     €{income_tax:,.2f}")
print(f"USC:            €{usc:,.2f}")
print(f"PRSI:           €{prsi:,.2f}")
print(f"MyFutureFund:   €{myfuturefund:,.2f}")
print(f"Take-home pay:  €{take_home:,.2f}")

print("\n--- Monthly ---")
print(f"Take-home pay:  €{monthly_take_home:,.2f}")
print(f"Safe rent:      €{rent_low:,.0f} to €{rent_high:,.0f}")