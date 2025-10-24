import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title and description
st.title("💵 ASB Financing Loan Repayment Simulator")
st.write("Explore how different repayment behaviors affect your ASB Financing loan schedule, total interest, and overall cost using linked visualizations.")

# Sidebar inputs
st.sidebar.header("Loan Parameters")
principal = st.sidebar.number_input("Financing Amount (RM)", value=50000, step=5000)
annual_rate = st.sidebar.number_input("Annual Profit Rate (%)", value=4.0, step=0.1)
term_years = st.sidebar.number_input("Financing Term (years)", value=10, step=1)
payment_behavior = st.sidebar.selectbox(
    "Repayment Behavior:",
    ["On-time (Standard Repayment)", "Early Settlement (Pay More)", "Late Payment (Pay Less)"]
)

# Simulation setup
months = int(term_years * 12)
monthly_rate = annual_rate / 100 / 12

# Monthly payment formula (standard amortization)
monthly_payment = (principal * monthly_rate) / (1 - (1 + monthly_rate) ** -months)
base_payment = monthly_payment  # reference for on-time scenario

# Adjust payment behavior
if "Early" in payment_behavior:
    monthly_payment *= 1.2  # pay 20% more
elif "Late" in payment_behavior:
    monthly_payment *= 0.8  # pay 20% less

# Simulate balance over time
balance = []
remaining = principal
total_profit = 0
months_to_payoff = 0

for i in range(1, months + 1):
    if remaining <= 0:
        break
    profit = remaining * monthly_rate
    principal_payment = monthly_payment - profit
    remaining -= principal_payment
    if remaining < 0:
        remaining = 0
    total_profit += profit
    months_to_payoff = i
    balance.append((i, remaining))

df = pd.DataFrame(balance, columns=["Month", "Remaining Balance"])

# Summary calculations
total_payment = monthly_payment * months_to_payoff
profit_or_loss = total_payment - principal

# Compare against on-time scenario (baseline)
on_time_profit = (principal * monthly_rate) / (1 - (1 + monthly_rate) ** -months) * months - principal
extra_cost = total_profit - on_time_profit
extra_cost_label = "Savings" if extra_cost < 0 else "Extra Cost"
extra_cost_value = abs(extra_cost)

# -------------------------------
# Linked View 1 – Financing Balance Over Time
# -------------------------------
st.subheader("📉 Financing Balance Over Time")
fig1, ax1 = plt.subplots()
ax1.plot(df["Month"], df["Remaining Balance"], color="green", linewidth=2)
ax1.set_title("ASB Financing Balance vs. Time")
ax1.set_xlabel("Month")
ax1.set_ylabel("Remaining Balance (RM)")
ax1.grid(True)
st.pyplot(fig1)

# -------------------------------
# Linked View 2 – Total Profit & Cost Breakdown
# -------------------------------
st.subheader("💹 Total Profit and Repayment Summary")
summary_df = pd.DataFrame({
    "Category": ["Principal", "Total Profit", "Total Repaid"],
    "Amount": [principal, total_profit, total_payment]
})

fig2, ax2 = plt.subplots()
ax2.bar(summary_df["Category"], summary_df["Amount"], color=["#1f77b4", "#ff7f0e", "#2ca02c"])
ax2.set_title("ASB Financing Cost Breakdown")
st.pyplot(fig2)

# -------------------------------
# Enhanced Payment Summary
# -------------------------------
st.markdown("### 📊 ASB Financing Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Profit (RM)", f"{total_profit:,.2f}")
col2.metric("Total Amount Repaid (RM)", f"{total_payment:,.2f}")
col3.metric("Time to Full Settlement", f"{months_to_payoff} months")
col4.metric(f"{extra_cost_label} (RM)", f"{extra_cost_value:,.2f}")

# -------------------------------
# Insights & Interpretations
# -------------------------------
if "Early" in payment_behavior:
    st.success("✅ Early settlement reduces total profit paid and shortens your ASB financing term.")
    st.info(f"💡 You saved approximately RM {extra_cost_value:,.2f} compared to standard repayment.")
elif "Late" in payment_behavior:
    st.warning("⚠️ Late repayments increase total profit paid and extend your financing period.")
    st.error(f"💸 You paid approximately RM {extra_cost_value:,.2f} more compared to standard repayment.")
else:
    st.info("📆 On-time repayments maintain your original ASB financing schedule and profit rate.")

st.caption("Note: This is a simplified simulation for educational purposes. Actual ASB financing terms may vary by bank or financing institution.")
