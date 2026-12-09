import pandas as pd
import streamlit as st

st.set_page_config(page_title="Personal Finance Dashboard", layout="wide")
st.title("Personal Finance Dashboard")

uploaded_file = st.file_uploader("Upload transactions CSV", type="csv")
if uploaded_file is None:
    st.info("Upload a CSV with columns: date, category, type, amount, description")
    st.stop()

df = pd.read_csv(uploaded_file)
df["date"] = pd.to_datetime(df["date"])
df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)

# Sidebar filters
categories = sorted(df["category"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Categories", categories, default=categories
)
filtered = df[df["category"].isin(selected_categories)]


total_income = filtered.loc[filtered["type"] == "Income", "amount"].sum()
total_expense = filtered.loc[filtered["type"] == "Expense", "amount"].sum()
net_savings = total_income - total_expense

col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"₹{total_income:,.2f}")
col2.metric("Total Expenses", f"₹{total_expense:,.2f}")
col3.metric("Net Savings", f"₹{net_savings:,.2f}")


expenses = filtered[filtered["type"] == "Expense"]
if not expenses.empty:
    by_cat = expenses.groupby("category", as_index=False)["amount"].sum()
    st.subheader("Expenses by Category")
    st.bar_chart(by_cat.set_index("category"))


st.subheader("Transaction")

st.plotly_chart(chart, width="stretch")