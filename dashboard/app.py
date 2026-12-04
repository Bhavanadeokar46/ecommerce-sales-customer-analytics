
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="E-Commerce Sales Analytics",
    page_icon="🛍️",
    layout="wide"
)

# --------------------------------------------------
# 2. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "online_retail_cleaned.csv"
RFM_PATH = BASE_DIR / "data" / "processed" / "rfm_customer_segments.csv"

# --------------------------------------------------
# 3. LOAD DATASETS
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["InvoiceDate"])


@st.cache_data
def load_rfm_data():
    return pd.read_csv(RFM_PATH)


if not DATA_PATH.exists():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

if not RFM_PATH.exists():
    st.error(f"RFM dataset not found: {RFM_PATH}")
    st.stop()

df = load_data()
rfm_df = load_rfm_data()

# --------------------------------------------------
# 4. DASHBOARD TITLE
# --------------------------------------------------

st.title("🛍️ E-Commerce Sales & Customer Analytics")

st.markdown(
    "### Explore business performance, sales trends and customer behaviour"
)

st.divider()


# --------------------------------------------------
# 5. DASHBOARD FILTER
# --------------------------------------------------

st.subheader("🔎 Filter Dashboard")

selected_country = st.selectbox(
    "Select Country",
    ["All Countries"] + sorted(
        df["Country"].dropna().unique().tolist()
    )
)

if selected_country == "All Countries":
    filtered_df = df.copy()
else:
    filtered_df = df[df["Country"] == selected_country]

st.sidebar.write("Selected:", selected_country)
st.sidebar.write("Rows:", len(filtered_df))
st.sidebar.write(
    "Countries:",
    filtered_df["Country"].nunique()
)


# --------------------------------------------------
# 6. CALCULATE KPIs
# --------------------------------------------------

normal_orders = filtered_df[
    filtered_df["TransactionType"] == "Normal"
]

total_sales = filtered_df.loc[
    filtered_df["TotalPrice"] > 0, "TotalPrice"
].sum()

net_revenue = filtered_df["TotalPrice"].sum()

total_orders = normal_orders["InvoiceNo"].nunique()

unique_customers = normal_orders["CustomerID"].nunique()

order_values = (
    normal_orders.groupby("InvoiceNo")["TotalPrice"].sum()
)

average_order_value = order_values.mean()

# --------------------------------------------------
# 7. DISPLAY KPI CARDS
# --------------------------------------------------

st.success("Dataset loaded successfully!")

st.subheader("📊 Business Performance Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("💰 Total Sales", f"£{total_sales:,.2f}")
col2.metric("📈 Net Revenue", f"£{net_revenue:,.2f}")
col3.metric("🛒 Total Orders", f"{total_orders:,}")
col4.metric("👥 Unique Customers", f"{unique_customers:,}")
col5.metric("🧾 Average Order Value", f"£{average_order_value:,.2f}")

st.caption(
    "Sales represents positive transaction revenue. "
    "Net revenue includes returns and cancellations. "
    "Orders count normal invoices only."
)

st.divider()

# --------------------------------------------------
# 8. DATASET PREVIEW
# --------------------------------------------------

st.subheader("📋 Dataset Preview")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# 9. MONTHLY REVENUE ANALYSIS
# --------------------------------------------------

st.subheader("📈 Monthly Revenue Trend")

monthly_revenue = (
    filtered_df.groupby("PurchaseMonth")["TotalPrice"]
    .sum()
    .reset_index()
)

fig_monthly = px.line(
    monthly_revenue,
    x="PurchaseMonth",
    y="TotalPrice",
    markers=True,
    title="Monthly Net Revenue",
    labels={
        "PurchaseMonth": "Month",
        "TotalPrice": "Revenue (£)"
    }
)

fig_monthly.update_layout(
    template="plotly_dark",
    xaxis_title="Month",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(fig_monthly, use_container_width=True)

st.divider()





# --------------------------------------------------
# COUNTRY-WISE REVENUE
# --------------------------------------------------

st.subheader("🌍 Country-wise Net Revenue")

if selected_country == "All Countries":

    country_revenue = (
        df.groupby("Country")["TotalPrice"]
        .sum()
        .nlargest(10)
        .sort_values()
        .reset_index()
    )

    fig_country = px.bar(
        country_revenue,
        x="TotalPrice",
        y="Country",
        orientation="h",
        title="Top 10 Countries by Net Revenue",
        text="TotalPrice",
        labels={
            "TotalPrice": "Net Revenue (£)",
            "Country": "Country"
        }
    )

    fig_country.update_traces(
        texttemplate="£%{x:,.0f}",
        textposition="outside"
    )

    fig_country.update_layout(
        template="plotly_dark",
        showlegend=False,
        xaxis_title="Net Revenue (£)",
        yaxis_title="Country"
    )

    st.plotly_chart(fig_country, use_container_width=True)

else:

    country_net_revenue = filtered_df["TotalPrice"].sum()

    st.metric(
        label=f"Net Revenue – {selected_country}",
        value=f"£{country_net_revenue:,.2f}"
    )


# --------------------------------------------------
# 11. TOP 10 PRODUCTS BY REVENUE
# --------------------------------------------------

st.subheader("🏆 Top 10 Products by Revenue")

top_products = (
    filtered_df[
        filtered_df["Description_Clean"].str.upper() != "POSTAGE"
    ]
    .groupby(["StockCode", "Description_Clean"])["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_products = px.bar(
    top_products,
    x="TotalPrice",
    y="Description_Clean",
    orientation="h",
    title="Top 10 Products by Net Revenue",
    labels={
        "TotalPrice": "Net Revenue (£)",
        "Description_Clean": "Product"
    },
    hover_data=["StockCode"]
)

fig_products.update_layout(
    template="plotly_dark",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig_products, use_container_width=True)

st.divider()

# --------------------------------------------------
# 12. CUSTOMER SEGMENTATION ANALYSIS (RFM)
# --------------------------------------------------

st.subheader("👥 Customer Segmentation")

# RFM dataset contains overall customer segments.
# This chart remains independent of the country filter.

segment_counts = (
    rfm_df["Customer_Segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = [
    "Customer Segment",
    "Customers"
]

fig_segments = px.pie(
    segment_counts,
    names="Customer Segment",
    values="Customers",
    title="Customer Distribution by RFM Segment",
    hole=0.4
)

fig_segments.update_layout(
    template="plotly_dark"
)

st.plotly_chart(fig_segments, use_container_width=True)

st.divider()

# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.caption(
    "E-Commerce Sales & Customer Analytics Dashboard | "
    "Built using Python, Pandas, Plotly and Streamlit"
)

# --------------------------------------------------
# CUSTOMER SEGMENT REVENUE ANALYSIS
# --------------------------------------------------

st.subheader("💰 Revenue Contribution by Customer Segment")

segment_revenue = (
    rfm_df.groupby("Customer_Segment")["Monetary"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

fig_segment_revenue = px.bar(
    segment_revenue,
    x="Monetary",
    y="Customer_Segment",
    orientation="h",
    title="Revenue Contribution by RFM Segment",
    labels={
        "Monetary": "Revenue (£)",
        "Customer_Segment": "Customer Segment"
    },
    text_auto=",.0f"
)

fig_segment_revenue.update_layout(
    template="plotly_dark",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(
    fig_segment_revenue,
    use_container_width=True
)


# --------------------------------------------------
# SALES VS RETURNS ANALYSIS
# --------------------------------------------------

st.subheader("📊 Sales vs Returns Analysis")

transaction_summary = (
    filtered_df.groupby("RevenueType")
    .agg(
        Total_Amount=("TotalPrice", "sum"),
        Transaction_Count=("InvoiceNo", "count")
    )
)

# Ensure all transaction categories are displayed
transaction_summary = (
    transaction_summary
    .reindex(["Sales", "Return", "Zero Value"], fill_value=0)
    .reset_index()
)
# Sales and Returns KPI Cards
total_sales = transaction_summary.loc[
    transaction_summary["RevenueType"] == "Sales", "Total_Amount"
].sum()

total_returns = transaction_summary.loc[
    transaction_summary["RevenueType"] == "Return", "Total_Amount"
].sum()

col1, col2 = st.columns(2)

col1.metric("💰 Total Sales", f"£{total_sales:,.2f}")
col2.metric(
    "↩️ Total Returns",
    f"-£{abs(total_returns):,.2f}" if total_returns < 0
    else f"£{total_returns:,.2f}"
)

fig_transactions = px.bar(
    transaction_summary,
    x="Total_Amount",
    y="RevenueType",
    orientation="h",
    color="RevenueType",
    title="Sales vs Returns by Revenue Type",
    text="Total_Amount",
    labels={
        "RevenueType": "Transaction Type",
        "Total_Amount": "Amount (£)"
    },
    color_discrete_map={
        "Sales": "#2ECC71",
        "Return": "#E74C3C",
        "Zero Value": "#3498DB"
    }
)

fig_transactions.update_traces(
    texttemplate="£%{x:,.2f}",
    textposition="outside"
)

fig_transactions.update_layout(
    template="plotly_dark",
    showlegend=False,
    xaxis_title="Amount (£)",
    yaxis_title="Transaction Type",
    bargap=0.55
)

st.plotly_chart(fig_transactions, use_container_width=True)
