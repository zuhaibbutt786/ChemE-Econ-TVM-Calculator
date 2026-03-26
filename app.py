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
cash_flows = [-initial_investment] + [annual_revenue] * project_life
npv = npf.npv(discount_rate, cash_flows)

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
    st.metric("Payback Period", f"{initial_investment/annual_revenue:.1f} Years")

# --- Visuals ---
st.write("---")
df = pd.DataFrame({"Year": list(range(project_life + 1)), "Cash Flow ($)": cash_flows})
df["Cumulative Cash Flow"] = df["Cash Flow ($)"].cumsum()

c1, c2 = st.columns([1, 2])
with c1:
    st.dataframe(df.style.format({"Cash Flow ($)": "{:,.0f}", "Cumulative Cash Flow": "{:,.0f}"}))
with c2:
    st.line_chart(df.set_index("Year")["Cumulative Cash Flow"])

# --- Student Information Footer ---
st.write("---")
st.markdown(
    """
    <div style="text-align: center; color: #555; padding: 20px; border-top: 1px solid #ddd;">
        <p style="margin-bottom: 5px;"><strong>Developed by:</strong></p>
        <h3 style="margin-top: 0px; color: #0e1117;">Shahzaib Shahid</h3>
        <p style="margin: 0;">Roll No: <strong>Che-2k23-R15</strong></p>
        <p style="margin: 0;"><strong>NFC IET Multan, Pakistan</strong></p>
    </div>
    """, 
    unsafe_allow_html=True
)
