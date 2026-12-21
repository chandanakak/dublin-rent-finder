# Dublin Rent Finder

**Live app: https://dublin-rent-finder.streamlit.app**

Find the Dublin areas you can afford, based on your real take-home pay.

Most rent advice uses gross salary. This app calculates take-home pay after Irish income tax,
USC, PRSI and MyFutureFund, then matches a safe rent budget (30% to 35% of monthly take-home pay)
with official 2025 rent data for 115 Dublin areas.

## Key findings

- On a €45,000 salary, a single person cannot safely afford a one-bed anywhere in Dublin.
  The safe budget is about €1,058 a month; the cheapest one-bed area (Balbriggan) averages €1,245.
- On €68,000, no two-bed area fits the safe budget of about €1,401 a month.
- Two-bed rents range from €1,551 (Rush) to €2,833 (Dalkey).

## Status

| Level | Feature | Status |
|---|---|---|
| 1 | Salary and take-home calculator | Done |
| 2 | Area rents (RTB data) and live website | Done |
| 3 | Transport (Luas, DART, bus) | Planned |
| 4 | Surroundings (supermarkets, parks) | Planned |
| 5 | Neighbourhood score | Planned |
| 6 | AI agent and evaluation | Planned |

## How it works

1. `src/salary.py` calculates income tax, USC, PRSI, MyFutureFund and take-home pay.
2. `src/rents.py` loads and cleans RTB rent data and finds areas within a budget.
3. `app.py` is the Streamlit website that connects both.

Tax rates live in `config/tax_rates.py`, so a new Budget needs only a config update.

## Run it locally

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    streamlit run app.py

Command-line version: `python -m src.finder`

## Data

- Rents: RTB Average Monthly Rent Report, CSO table RIA02 (CC BY 4.0), 2025, all property types.
- The raw file (46 MB) is not stored in the repo. `data/dublin_rents_2025.csv` is the cleaned 23 KB extract the app uses.
- Cleaning: kept Dublin areas only, removed missing values (66% of the raw table), removed the county-level average and fixed spacing in area names.

## Validation

Take-home pay was compared with an independent online Irish salary calculator for €68,000.
Income tax, USC and MyFutureFund matched exactly. The only difference was €76.50 in PRSI,
because the online tool blends the 2026 rates (4.20% to September, 4.35% from October).

## Assumptions and limitations

- Single person, PAYE employee, 2026 tax rates.
- PRSI uses 4.35% for the full year. The PRSI credit for weekly earnings between €352 and €424 is not included.
- MyFutureFund uses 1.5% of salary up to €80,000.
- RTB figures are averages of registered rents in 2025. They lag the live market, and current asking rents are likely higher.
- Some areas (for example Cherrywood) are not in the RTB data.
- This is a portfolio project, not financial advice.
