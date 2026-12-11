# Dublin Rent Finder

A tool that tells you how much rent you can afford in Dublin, based on your real take-home pay.

Most rent advice uses gross salary. This project calculates take-home pay after Irish
income tax, USC, PRSI and MyFutureFund, then suggests a safe rent range of 30% to 35%
of monthly take-home pay.

## Status

| Level | Feature | Status |
|---|---|---|
| 1 | Salary and take-home calculator | Done |
| 2 | Area rents (RTB data) and first website | Next |
| 3 | Transport (Luas, DART, bus) | Planned |
| 4 | Surroundings (supermarkets, parks) | Planned |
| 5 | Neighbourhood score and full website | Planned |
| 6 | AI agent and evaluation | Planned |

## Level 1: Salary calculator

Enter a yearly salary. The calculator shows:

- Income tax (20% and 40% bands, minus personal and employee tax credits)
- USC (four bands, with the €13,000 exemption)
- PRSI (employee Class A)
- MyFutureFund (auto-enrolment pension, optional)
- Yearly and monthly take-home pay
- Safe monthly rent range (30% to 35% of take-home pay)

Example for €68,000 with MyFutureFund:

| Item | Amount |
|---|---|
| Income tax | €14,400.00 |
| USC | €1,572.82 |
| PRSI | €2,958.00 |
| MyFutureFund | €1,020.00 |
| Take-home (year) | €48,049.18 |
| Safe rent (month) | €1,201 to €1,401 |

## How to run

Requires Python 3. From the project folder:

    python -m src.salary

## Project structure

    dublin-rent-finder/
        config/tax_rates.py    # tax rates, updated each Budget
        src/salary.py          # calculation logic

Tax rates live in a separate config file, so a new Budget needs only a config update.

## Validation

Results were compared with an independent online Irish salary calculator for €68,000.
Income tax, USC and MyFutureFund matched exactly. The only difference was €76.50 in PRSI,
because the online tool blends the 2026 rates (4.20% to September, 4.35% from October)
while this project uses the current 4.35% rate for the full year.

## Assumptions and limitations

- Single person, PAYE employee, 2026 tax rates
- PRSI uses the current 4.35% rate for the full year
- The PRSI credit for weekly earnings between €352 and €424 is not included
- MyFutureFund uses 1.5% of salary up to €80,000
- Salaries above €250,000 ask for confirmation, to catch typing mistakes
- This is a portfolio project, not financial advice
