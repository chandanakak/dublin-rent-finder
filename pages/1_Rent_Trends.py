import pandas as pd
import streamlit as st

from src.estimate import TEST_YEARS, YEARS_BACK, backtest, estimate, rents_by_year


@st.cache_data
def get_history():
    """Load the rent history once and keep it in memory."""
    return pd.read_csv("data/dublin_rent_history.csv")


st.set_page_config(page_title="Dublin Rent Trends", page_icon="📈")
st.title("📈 Dublin Rent Trends")

# --- Inputs ---
bedrooms = st.selectbox("Bedrooms", ["One bed", "Two bed", "Three bed"], index=1)
table = rents_by_year(get_history(), bedrooms)
areas = [area for area in table[table[2025].notna()].index if area != "Dublin"]
area = st.selectbox("Area", areas)

# --- 2026 estimate, using the Dublin growth rate ---
needed = range(min(TEST_YEARS) - 1 - YEARS_BACK, max(TEST_YEARS) + 1)
complete = table.dropna(subset=list(needed))
errors = sorted(backtest(complete, "dublin"))
margin = errors[int(len(errors) * 0.8)]

rent_2025 = table.loc[area, 2025]
rent_2026 = estimate(table, 2026, "dublin")[area]
low = rent_2026 * (1 - margin / 100)
high = rent_2026 * (1 + margin / 100)

col1, col2 = st.columns(2)
col1.metric("2025 average rent", f"€{rent_2025:,.0f}")
col2.metric("2026 estimate", f"€{rent_2026:,.0f}", f"{(rent_2026 / rent_2025 - 1) * 100:.1f}%", delta_color="off")
st.write(f"Likely range: **€{low:,.0f} to €{high:,.0f}** a month")

# --- Trend chart ---
st.subheader(f"{bedrooms} rent, 2008 to 2025")
chart = table.loc[[area, "Dublin"]].T
chart.columns = [area, "Dublin average"]
chart.index = chart.index.astype(str)
st.line_chart(chart, x_label="Year", y_label="Average rent (€ / month)")

st.caption(
    "Data: RTB average rents (CSO table RIA02). The estimate assumes rents keep growing at "
    f"Dublin's average rate for the last {YEARS_BACK} years. In tests on 2023 to 2025, about "
    "80% of estimates were inside this range. It is an estimate, not a guarantee."
)
