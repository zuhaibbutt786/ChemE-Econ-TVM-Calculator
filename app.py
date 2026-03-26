import streamlit as st
import numpy_financial as npf
import pandas as pd

# Page Config
st.set_page_config(page_title="ChemE Econ: TVM Calculator", layout="wide")

st.title("🧪 Chemical Engineering Economics")
st.subheader("Time Value of Money (TVM) & Project Evaluation")

# --- Sidebar Inputs ---
st.sidebar.header("Project Parameters")
initial_investment = st.sidebar.number_input("Initial Capital Investment ($)", min_value=0.0, value=1000000.0, step=50000.0)
annual_revenue = st.sidebar.number_input("Estimated Annual Cash Flow ($)", value=250000.0)
project_life = st.sidebar.slider("Project Life (Years)", 1, 30, 10)
discount_rate = st.sidebar.slider("MARR / Discount Rate (%)", 0.0, 25.0, 10.0) / 100

# --- Calculations ---
# Cash flow list: [ -Initial, Year1, Year2 ... YearN ]
cash_flows = [-initial_investment] + [annual_revenue] * project_life

# 1. Net Present Value (NPV)
npv = npf.npv(discount_rate, cash_flows)

# 2. Future Value (FV) of the investment
fv = npf.fv(discount_rate, project_life, -annual_revenue, initial_investment)

# 3. Internal Rate of Return (IRR)
try:
    irr = npf.irr(cash_flows)
except:
    irr = 0

# --- Display Results ---
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Net Present Value (NPV)", f"${npv:,.2f}")
    if npv > 0:
        st.success("Project is Economically Feasible")
    else:
        st.error("Project is NOT Economically Feasible")

with col2:
    st.metric("Internal Rate of Return (IRR)", f"{irr*100:.2f}%")
    
with col3:
    st.metric("Future Value (FV)", f"${abs(fv):,.2f}")

# --- Cash Flow Table & Chart ---
st.write("---")
st.write("### Project Cash Flow Projection")

df = pd.DataFrame({
    "Year": list(range(project_life + 1)),
    "Cash Flow ($)": cash_flows
})
df["Cumulative Cash Flow"] = df["Cash Flow ($)"].cumsum()

col_left, col_right = st.columns([1, 2])

with col_left:
    st.dataframe(df.style.format({"Cash Flow ($)": "{:,.0f}", "Cumulative Cash Flow": "{:,.0f}"}))

with col_right:
    st.line_chart(df.set_index("Year")["Cumulative Cash Flow"])

st.info("**ChemE Context:** In chemical plants, NPV helps decide between different reactor configurations or energy recovery systems where the initial Capex is high but Opex savings occur over time.")
