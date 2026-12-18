import pandas as pd
import streamlit as st

from src.salary import calculate_take_home
from src.rents import load_dublin_rents, affordable_areas


@st.cache_data
def get_rents():
    """Load the rent data once and keep it in memory."""
    return pd.read_csv("data/dublin_rents_2025.csv")


st.set_page_config(page_title="Dublin Rent Finder", page_icon="🏠")
st.title("🏠 Dublin Rent Finder")
st.write("Find the Dublin areas you can afford, based on your real take-home pay.")

# --- Inputs ---
salary = st.number_input("Yearly salary (€)", min_value=0, max_value=1000000, value=45000, step=1000)
in_myfuturefund = st.checkbox("I'm in MyFutureFund (auto-enrolment pension)", value=True)
bedrooms = st.selectbox("Bedrooms", ["One bed", "Two bed", "Three bed", "Four plus bed"])

if salary > 0:
    result = calculate_take_home(salary, in_myfuturefund)

    # --- Take-home and rent budget ---
    col1, col2 = st.columns(2)
    col1.metric("Monthly take-home", f"€{result['monthly_take_home']:,.0f}")
    col2.metric("Safe rent per month", f"€{result['rent_low']:,.0f} to €{result['rent_high']:,.0f}")

    with st.expander("See the yearly breakdown"):
        breakdown = pd.DataFrame({
            "Item": ["Gross salary", "Income tax", "USC", "PRSI", "MyFutureFund", "Take-home pay"],
            "Yearly": [
                f"€{result['salary']:,.2f}",
                f"€{result['income_tax']:,.2f}",
                f"€{result['usc']:,.2f}",
                f"€{result['prsi']:,.2f}",
                f"€{result['myfuturefund']:,.2f}",
                f"€{result['take_home']:,.2f}",
            ],
        })
        st.table(breakdown)

    # --- Affordable areas ---
    rents = get_rents()
    areas = affordable_areas(rents, result["rent_high"], bedrooms)
    rent_column = {"Rent": st.column_config.NumberColumn("Average rent (€ / month)", format="€%.0f")}

    st.subheader(f"{bedrooms} areas within €{result['rent_high']:,.0f} a month")
    if areas.empty:
        st.warning("No Dublin area fits this budget. These are the 5 cheapest:")
        cheapest = rents[rents["Bedrooms"] == bedrooms].sort_values("Rent").head(5)
        st.dataframe(cheapest[["Location", "Rent"]], hide_index=True, column_config=rent_column)
    else:
        word = "area" if len(areas) == 1 else "areas"
        st.success(f"{len(areas)} {word} found.")
        st.dataframe(areas[["Location", "Rent"]], hide_index=True, column_config=rent_column)

st.caption("Data: RTB Average Monthly Rent Report 2025 (CSO table RIA02). Tax rates: 2026, single PAYE employee. Not financial advice.")
