import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Coffee Roaster Optimizer", layout="wide")
st.title("☕ Coffee Roaster Margin & Risk Optimizer")

@st.cache_data
def load_data():
    df = pd.read_csv('coffee_operations.csv', parse_dates=['week'])
    return df

df = load_data()

st.sidebar.header("What‑If Scenario")
bean_price_adj = st.sidebar.slider("Green bean price adjustment (%)", -20, 20, 0) / 100
shipping_adj = st.sidebar.slider("Shipping rate adjustment (%)", -30, 30, 0) / 100

# Apply adjustments to last week's data
last_week = df.iloc[-1].copy()
new_bean = last_week['avg_bean_price'] * (1 + bean_price_adj)
new_shipping = last_week['avg_shipping_rate'] * (1 + shipping_adj)
new_profit = last_week['weekly_profit'] - (new_bean - last_week['avg_bean_price']) * last_week['total_lbs'] - (new_shipping - last_week['avg_shipping_rate']) * (last_week['total_lbs'] / 20000)

st.subheader("Current vs Scenario")
col1, col2 = st.columns(2)
col1.metric("Bean Price ($/lb)", f"{last_week['avg_bean_price']:.2f}", f"{new_bean:.2f}")
col2.metric("Weekly Profit", f"${last_week['weekly_profit']:.0f}", f"${new_profit:.0f}", delta_color="inverse")

st.subheader("Historical Trends")
fig = px.line(df, x='week', y=['avg_bean_price', 'weekly_profit'], title='Bean Price and Profit Over Time')
st.plotly_chart(fig)

st.subheader("Risk Metrics")
st.metric("Weeks with Negative Profit", (df['weekly_profit'] < 0).sum())
st.metric("Average Spot Premium Paid", f"${df['spot_premium_paid'].mean():.0f} per week")