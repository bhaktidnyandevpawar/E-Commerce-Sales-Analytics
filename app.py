import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="E-Commerce Intelligence",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# PROFESSIONAL DESIGN
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FB;
    }

    h1, h2, h3 {
        color: #172B4D;
    }

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #E5EAF1;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
    }

    [data-testid="stSidebar"] {
        background-color: #172B4D;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD AND VALIDATE FINAL CLEANED DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    file_path = (
        Path(__file__).resolve().parent
        / "data"
        / "cleaned"
        / "cleaned_ecommerce_sales.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {file_path}"
        )

    data = pd.read_csv(file_path)
    data.columns = data.columns.str.strip()

    required_columns = [
        "Order_ID",
        "Customer_Name",
        "Order_Date",
        "Product",
        "Category",
        "Quantity",
        "Price",
        "Status",
        "Total"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Required columns missing from dataset: "
            + ", ".join(missing_columns)
        )

    data["Order_Date"] = pd.to_datetime(
        data["Order_Date"],
        errors="coerce"
    )

    for column in ["Quantity", "Price", "Total"]:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    return data


try:
    df = load_data()

except (FileNotFoundError, ValueError) as error:
    st.error(str(error))
    st.info(
        "Please check that the final cleaned CSV is saved at "
        "data/cleaned/cleaned_ecommerce_sales.csv."
    )
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("📊 E-Commerce BI")
st.sidebar.caption("Business Intelligence Platform")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

filtered_df = df.copy()

valid_dates = df["Order_Date"].dropna()

if not valid_dates.empty:
    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    date_range = st.sidebar.date_input(
        "Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start_date, end_date = date_range

        date_mask = df["Order_Date"].dt.date.between(
            start_date,
            end_date
        )

        # Keep undated records visible and disclose this below.
        date_mask = date_mask | df["Order_Date"].isna()
        filtered_df = df[date_mask].copy()

    elif hasattr(date_range, "year"):
        # Streamlit may return one date while the user is selecting a range.
        date_mask = (
            df["Order_Date"].dt.date == date_range
        ) | df["Order_Date"].isna()
        filtered_df = df[date_mask].copy()

category_filter = filtered_df["Category"].fillna("Uncategorized")
categories = sorted(category_filter.unique().tolist())

selected_categories = st.sidebar.multiselect(
    "Product Categories",
    options=categories,
    default=categories
)

filtered_df = filtered_df[
    category_filter.isin(selected_categories)
].copy()

statuses = sorted(
    filtered_df["Status"].dropna().unique().tolist()
)

selected_statuses = st.sidebar.multiselect(
    "Order Status",
    options=statuses,
    default=statuses
)

filtered_df = filtered_df[
    filtered_df["Status"].isin(selected_statuses)
].copy()

st.sidebar.divider()
st.sidebar.caption("Data source: Final Cleaned E-Commerce Dataset")


# --------------------------------------------------
# PREPARE FILTERED ANALYSIS DATA
# --------------------------------------------------

unique_orders = filtered_df.drop_duplicates(
    subset="Order_ID"
).copy()

delivered_df = filtered_df[
    filtered_df["Status"] == "Delivered"
].copy()

total_orders = unique_orders["Order_ID"].nunique()
delivered_orders = delivered_df["Order_ID"].nunique()

delivery_rate = (
    delivered_orders / total_orders * 100
    if total_orders > 0 else 0
)

# Sum known delivered totals only. Missing values are not treated as revenue.
known_revenue_orders = delivered_df.loc[
    delivered_df["Total"].notna(), "Order_ID"
].nunique()

known_revenue = (
    delivered_df["Total"].sum(min_count=1)
    if known_revenue_orders > 0 else 0
)

# Average uses only delivered orders with a recorded Total.
average_known_order_value = (
    known_revenue / known_revenue_orders
    if known_revenue_orders > 0 else 0
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("E-Commerce Business Intelligence")

st.markdown(
    "Executive overview of sales performance, "
    "product trends and customer behaviour."
)

st.caption(
    "ANALYTICS DASHBOARD  |  WEEK 1 DATA SCIENCE PROJECT"
)

st.caption(
    f"Showing {total_orders:,} unique orders after applying the selected filters."
)

if not valid_dates.empty:
    st.caption(
        "Note: Records with missing order dates remain included "
        "when a date range is selected."
    )

st.divider()


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("Business Performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c2.metric(
    "Delivered Orders",
    f"{delivered_orders:,}"
)

c3.metric(
    "Delivery Rate",
    f"{delivery_rate:.1f}%"
)

c4.metric(
    "Known Delivered Revenue",
    f"₹{known_revenue:,.2f}"
)

st.caption(
    f"{known_revenue_orders} of {delivered_orders} delivered orders "
    f"have a recorded Total. Average known revenue per delivered order "
    f"with a recorded Total: ₹{average_known_order_value:,.2f}."
)

st.divider()


# --------------------------------------------------
# MONTHLY REVENUE AND ORDER STATUS
# --------------------------------------------------

left, right = st.columns([1.5, 1])

with left:
    st.subheader("Monthly Delivered Revenue")

    dated_filtered_orders = filtered_df[
        filtered_df["Order_Date"].notna()
    ]

    if not dated_filtered_orders.empty:
        # Create a continuous monthly index for the selected data period.
        month_start = (
            dated_filtered_orders["Order_Date"]
            .min()
            .to_period("M")
            .to_timestamp()
        )

        month_end = (
            dated_filtered_orders["Order_Date"]
            .max()
            .to_period("M")
            .to_timestamp()
        )

        all_months = pd.date_range(
            start=month_start,
            end=month_end,
            freq="MS"
        )

        delivered_with_dates = delivered_df[
            delivered_df["Order_Date"].notna()
        ].copy()

        if not delivered_with_dates.empty:
            delivered_with_dates = delivered_with_dates.set_index(
                "Order_Date"
            )

            monthly_revenue = (
                delivered_with_dates["Total"]
                .resample("MS")
                .sum(min_count=1)
            )

            monthly_order_counts = (
                delivered_with_dates["Order_ID"]
                .resample("MS")
                .nunique()
            )

            monthly_missing_revenue_counts = (
                delivered_with_dates["Total"].isna()
                .resample("MS")
                .sum()
            )

        else:
            monthly_revenue = pd.Series(dtype="float64")
            monthly_order_counts = pd.Series(dtype="int64")
            monthly_missing_revenue_counts = pd.Series(dtype="int64")

        monthly_sales = pd.DataFrame(index=all_months)

        monthly_sales["Revenue"] = monthly_revenue.reindex(all_months)

        monthly_sales["Delivered Orders"] = (
            monthly_order_counts.reindex(
                all_months,
                fill_value=0
            )
        )

        monthly_sales["Orders Missing Revenue"] = (
            monthly_missing_revenue_counts.reindex(
                all_months,
                fill_value=0
            )
        )

        # A month with no delivered orders has revenue 0.
        # A month with delivered orders but missing Total remains NaN.
        monthly_sales.loc[
            monthly_sales["Delivered Orders"] == 0,
            "Revenue"
        ] = 0

        monthly_sales = monthly_sales.reset_index(
            names="Month"
        )

        monthly_sales["Month"] = (
            monthly_sales["Month"].dt.strftime("%Y-%m")
        )

        fig_revenue = px.line(
            monthly_sales,
            x="Month",
            y="Revenue",
            markers=True,
            template="plotly_white",
            labels={
                "Month": "Month",
                "Revenue": "Known Revenue (₹)"
            },
            hover_data=["Delivered Orders", "Orders Missing Revenue"]
        )

        fig_revenue.update_traces(
            line=dict(color="#3478C8", width=3),
            marker=dict(size=8),
            connectgaps=False
        )

        fig_revenue.update_layout(
            height=370,
            margin=dict(l=10, r=10, t=25, b=10),
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            fig_revenue,
            use_container_width=True
        )

        st.caption(
            "The chart uses recorded Total values only. Hover over a month "
            "to see delivered orders and how many have missing revenue. "
            "Missing amounts are not estimated or replaced with zero."
        )

    else:
        st.info("No dated orders are available for this selection.")

with right:
    st.subheader("Order Status Overview")

    status_data = (
        unique_orders["Status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Orders")
    )

    if not status_data.empty:
        fig_status = px.pie(
            status_data,
            names="Status",
            values="Orders",
            hole=0.62,
            template="plotly_white"
        )

        fig_status.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig_status.update_layout(
            height=370,
            margin=dict(l=10, r=10, t=25, b=10),
            legend_title_text="Order Status"
        )

        st.plotly_chart(
            fig_status,
            use_container_width=True
        )
    else:
        st.info("No order status records for this selection.")

st.divider()


# --------------------------------------------------
# PRODUCT AND CUSTOMER ANALYSIS
# --------------------------------------------------

left, right = st.columns(2)

with left:
    st.subheader("Top Products by Delivered Quantity")

    product_data = (
        delivered_df.groupby("Product")["Quantity"]
        .sum(min_count=1)
        .dropna()
        .sort_values(ascending=True)
        .reset_index()
    )

    if not product_data.empty:
        fig_products = px.bar(
            product_data,
            x="Quantity",
            y="Product",
            orientation="h",
            text="Quantity",
            template="plotly_white",
            color_discrete_sequence=["#16A6A1"]
        )

        fig_products.update_layout(
            height=400,
            xaxis_title="Delivered Units",
            yaxis_title="Product",
            showlegend=False
        )

        st.plotly_chart(
            fig_products,
            use_container_width=True
        )
    else:
        st.info("No delivered product quantities for this selection.")

with right:
    st.subheader("Top 5 Customers by Known Revenue")

    customer_data = (
        delivered_df.dropna(subset=["Total"])
        .groupby("Customer_Name")["Total"]
        .sum()
        .nlargest(5)
        .sort_values()
        .reset_index()
    )

    if not customer_data.empty:
        fig_customers = px.bar(
            customer_data,
            x="Total",
            y="Customer_Name",
            orientation="h",
            text_auto=",.2f",
            template="plotly_white",
            color_discrete_sequence=["#3478C8"]
        )

        fig_customers.update_layout(
            height=400,
            xaxis_title="Known Delivered Revenue (₹)",
            yaxis_title="Customer",
            showlegend=False
        )

        st.plotly_chart(
            fig_customers,
            use_container_width=True
        )
    else:
        st.info("No known delivered customer revenue for this selection.")

st.divider()


# --------------------------------------------------
# DETAILED DATA TABLE AND DOWNLOAD
# --------------------------------------------------

st.subheader("Detailed Order Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Dataset",
    data=csv_data,
    file_name="filtered_ecommerce_sales.csv",
    mime="text/csv"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Business note: Revenue metrics include recorded Total values "
    "from delivered orders only. Missing revenue values are not "
    "assumed to be zero. Filters apply to all dashboard sections."
)

st.caption(
    "This dashboard analyses the supplied e-commerce dataset "
    "and does not represent the entire e-commerce market."
)
