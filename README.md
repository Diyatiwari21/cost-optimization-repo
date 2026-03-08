import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Cost Optimization Dashboard",
    page_icon="📊",
    layout="wide"
)

import pandas as pd
import matplotlib.pyplot as plt

# Custom Professional Theme
st.markdown("""
<style>
.main {
background-color: #0E1117;
}

h1 {
color: #00C6FF;
text-align: center;
}

[data-testid="metric-container"] {
background-color: #1E1E1E;
border-radius: 10px;
padding: 15px;
border: 1px solid #333;
}
</style>
""", unsafe_allow_html=True)

# Load dataset
df = pd.read_csv("train 2.csv")

# KPIs
total_sales = df["Sales"].sum()
total_orders = df["Order ID"].nunique()
avg_order = df["Sales"].mean()

# Dashboard Title
st.title("Cost Optimization Dashboard")

# KPI Row
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", round(total_sales,2))
col2.metric("Total Orders", total_orders)
col3.metric("Average Order Value", round(avg_order,2))

# ROW 2
col4, col5 = st.columns(2)

# Sales by Category
with col4:

    category_sales = df.groupby("Category")["Sales"].sum()

    fig, ax = plt.subplots()

    category_sales.plot(
        kind="bar",
        color=["#00C6FF","#FF4B4B","#FFD700"],
        ax=ax
    )

    ax.set_title("Sales by Category")

    st.pyplot(fig)

# Regional Sales
with col5:

    region_sales = df.groupby("Region")["Sales"].sum()

    fig, ax = plt.subplots()

    region_sales.plot(
        kind="bar",
        color=["#6C63FF","#00C9A7","#F9A826","#FF6F91"],
        ax=ax
    )

    ax.set_title("Regional Sales Distribution")

    st.pyplot(fig)

# ROW 3
col6, col7 = st.columns(2)

# Monthly Sales Trend
with col6:

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

    df = df.dropna(subset=["Order Date"])

    df["Month"] = df["Order Date"].dt.month

    monthly_sales = df.groupby("Month")["Sales"].sum()

    fig, ax = plt.subplots()

    monthly_sales.plot(
        marker="o",
        linewidth=3,
        color="#00C6FF",
        ax=ax
    )

    ax.set_title("Monthly Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")

    st.pyplot(fig)

# Sub Category Sales
with col7:

    subcat_sales = df.groupby("Sub-Category")["Sales"].sum()

    fig, ax = plt.subplots()

    subcat_sales.plot(
        kind="barh",
        color="#FF4B4B",
        ax=ax
    )

    ax.set_title("Sub Category Sales")

    st.pyplot(fig)
