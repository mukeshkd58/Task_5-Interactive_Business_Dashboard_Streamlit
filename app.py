import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Global Superstore Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------
def normalize_column_name(column_name: str) -> str:
    """
    Normalize a column name so different formats such as Customer.ID,
    Customer ID, customer_id, and customer-name can be matched reliably.
    """
    return (
        str(column_name)
        .strip()
        .lower()
        .replace(".", "")
        .replace("_", "")
        .replace("-", "")
        .replace(" ", "")
    )


def format_currency(value):
    """Format a number as currency."""
    return f"${value:,.0f}"


def format_number(value):
    """Format a number with commas."""
    return f"{value:,.0f}"


def format_percent(value):
    """Format a decimal value as a percentage."""
    return f"{value:.2%}"


def create_download_csv(dataframe):
    """Convert a dataframe to CSV bytes for Streamlit download button."""
    return dataframe.to_csv(index=False).encode("utf-8")


@st.cache_data
def load_data(file_path: str = "superstore.csv") -> pd.DataFrame:
    """
    Load, clean, and preprocess the Global Superstore dataset.
    The function is cached so the dashboard runs faster after the first load.
    """
    df = pd.read_csv(file_path)

    # Clean extra spaces from column names
    df.columns = df.columns.str.strip()

    # Standardize common Global Superstore column names
    canonical_columns = {
        "customerid": "Customer ID",
        "customername": "Customer Name",
        "orderdate": "Order Date",
        "orderid": "Order ID",
        "orderpriority": "Order Priority",
        "productid": "Product ID",
        "productname": "Product Name",
        "rowid": "Row ID",
        "shipdate": "Ship Date",
        "shipmode": "Ship Mode",
        "shippingcost": "Shipping Cost",
        "subcategory": "Sub-Category",
        "sub category": "Sub-Category",
        "category": "Category",
        "region": "Region",
        "segment": "Segment",
        "sales": "Sales",
        "profit": "Profit",
        "quantity": "Quantity",
        "discount": "Discount",
        "country": "Country",
        "city": "City",
        "state": "State",
        "market": "Market",
        "year": "Year",
    }

    rename_dict = {}
    for col in df.columns:
        key = normalize_column_name(col)
        if key in canonical_columns:
            rename_dict[col] = canonical_columns[key]

    df = df.rename(columns=rename_dict)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert date columns
    for date_col in ["Order Date", "Ship Date"]:
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

    # Convert numeric columns
    numeric_columns = ["Sales", "Profit", "Quantity", "Discount", "Shipping Cost"]
    for col in numeric_columns:
        if col in df.columns:
            if df[col].dtype == "object":
                df[col] = (
                    df[col]
                    .astype(str)
                    .str.replace(",", "", regex=False)
                    .str.replace("$", "", regex=False)
                    .str.replace("%", "", regex=False)
                )
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Handle missing values
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(df[col].median())

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna("Unknown")

    # Create time-based columns from Order Date
    if "Order Date" in df.columns:
        df["Year"] = df["Order Date"].dt.year
        df["Month"] = df["Order Date"].dt.month
        df["Month Name"] = df["Order Date"].dt.month_name()
        df["Quarter"] = "Q" + df["Order Date"].dt.quarter.astype("Int64").astype(str)

    return df


def apply_multiselect_filter(dataframe, column_name, selected_values):
    """Apply a multiselect filter only when the column and selected values exist."""
    if column_name in dataframe.columns and selected_values:
        return dataframe[dataframe[column_name].isin(selected_values)]
    return dataframe


def aggregate_data(dataframe, group_col, value_cols):
    """Aggregate numeric columns by a categorical column."""
    if group_col not in dataframe.columns:
        return pd.DataFrame()

    available_values = [col for col in value_cols if col in dataframe.columns]
    if not available_values:
        return pd.DataFrame()

    grouped = (
        dataframe.groupby(group_col, as_index=False)[available_values]
        .sum()
        .sort_values(available_values[0], ascending=False)
    )
    return grouped


# ---------------------------------------------------------
# Load data
# ---------------------------------------------------------
try:
    df = load_data("superstore.csv")
except FileNotFoundError:
    st.error("superstore.csv file not found. Please keep superstore.csv in the same folder as app.py.")
    st.stop()

# ---------------------------------------------------------
# Dashboard title and description
# ---------------------------------------------------------
st.title("📊 Global Superstore Business Performance Dashboard")

st.markdown(
    """
    This interactive Business Intelligence dashboard analyzes sales, profit, customer contribution,
    segment performance, category performance, sub-category performance, and regional business trends.
    Use the sidebar filters to explore business performance dynamically.
    """
)

# ---------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------
st.sidebar.header("🔎 Dashboard Filters")

filtered_df = df.copy()

if "Region" in df.columns:
    region_options = sorted(df["Region"].dropna().unique())
    selected_regions = st.sidebar.multiselect(
        "Select Region",
        options=region_options,
        default=region_options
    )
    filtered_df = apply_multiselect_filter(filtered_df, "Region", selected_regions)

if "Category" in df.columns:
    category_options = sorted(filtered_df["Category"].dropna().unique())
    selected_categories = st.sidebar.multiselect(
        "Select Category",
        options=category_options,
        default=category_options
    )
    filtered_df = apply_multiselect_filter(filtered_df, "Category", selected_categories)

if "Sub-Category" in df.columns:
    subcategory_options = sorted(filtered_df["Sub-Category"].dropna().unique())
    selected_subcategories = st.sidebar.multiselect(
        "Select Sub-Category",
        options=subcategory_options,
        default=subcategory_options
    )
    filtered_df = apply_multiselect_filter(filtered_df, "Sub-Category", selected_subcategories)

if "Segment" in df.columns:
    segment_options = sorted(filtered_df["Segment"].dropna().unique())
    selected_segments = st.sidebar.multiselect(
        "Select Segment",
        options=segment_options,
        default=segment_options
    )
    filtered_df = apply_multiselect_filter(filtered_df, "Segment", selected_segments)

if "Year" in df.columns:
    year_options = sorted([int(year) for year in filtered_df["Year"].dropna().unique()])
    selected_years = st.sidebar.multiselect(
        "Select Year",
        options=year_options,
        default=year_options
    )
    filtered_df = filtered_df[filtered_df["Year"].isin(selected_years)]

if filtered_df.empty:
    st.warning("No records match the selected filters. Please adjust the sidebar filters.")
    st.stop()

# ---------------------------------------------------------
# KPI calculations
# ---------------------------------------------------------
total_sales = filtered_df["Sales"].sum() if "Sales" in filtered_df.columns else 0
total_profit = filtered_df["Profit"].sum() if "Profit" in filtered_df.columns else 0
total_orders = filtered_df["Order ID"].nunique() if "Order ID" in filtered_df.columns else len(filtered_df)

if "Customer ID" in filtered_df.columns:
    total_customers = filtered_df["Customer ID"].nunique()
elif "Customer Name" in filtered_df.columns:
    total_customers = filtered_df["Customer Name"].nunique()
else:
    total_customers = 0

total_quantity = filtered_df["Quantity"].sum() if "Quantity" in filtered_df.columns else 0
profit_margin = (total_profit / total_sales) if total_sales != 0 else 0

# ---------------------------------------------------------
# KPI cards
# ---------------------------------------------------------
st.subheader("📌 Key Performance Indicators")

kpi_1, kpi_2, kpi_3 = st.columns(3)
kpi_1.metric("Total Sales", format_currency(total_sales))
kpi_2.metric("Total Profit", format_currency(total_profit))
kpi_3.metric("Total Orders", format_number(total_orders))

kpi_4, kpi_5, kpi_6 = st.columns(3)
kpi_4.metric("Total Customers", format_number(total_customers))
kpi_5.metric("Profit Margin", format_percent(profit_margin))
kpi_6.metric("Total Quantity Sold", format_number(total_quantity))

st.divider()

# ---------------------------------------------------------
# Region analysis
# ---------------------------------------------------------
st.subheader("🌍 Regional Performance")

region_col1, region_col2 = st.columns(2)

region_sales = aggregate_data(filtered_df, "Region", ["Sales"])
if not region_sales.empty:
    fig_region_sales = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        title="Sales by Region",
        text_auto=".2s"
    )
    fig_region_sales.update_layout(xaxis_title="Region", yaxis_title="Sales")
    region_col1.plotly_chart(fig_region_sales, use_container_width=True)

region_profit = aggregate_data(filtered_df, "Region", ["Profit"])
if not region_profit.empty:
    fig_region_profit = px.bar(
        region_profit,
        x="Region",
        y="Profit",
        title="Profit by Region",
        text_auto=".2s"
    )
    fig_region_profit.update_layout(xaxis_title="Region", yaxis_title="Profit")
    region_col2.plotly_chart(fig_region_profit, use_container_width=True)

# ---------------------------------------------------------
# Category analysis
# ---------------------------------------------------------
st.subheader("🧾 Category Performance")

category_col1, category_col2 = st.columns(2)

category_sales = aggregate_data(filtered_df, "Category", ["Sales"])
if not category_sales.empty:
    fig_category_sales = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Sales by Category",
        text_auto=".2s"
    )
    fig_category_sales.update_layout(xaxis_title="Category", yaxis_title="Sales")
    category_col1.plotly_chart(fig_category_sales, use_container_width=True)

category_profit = aggregate_data(filtered_df, "Category", ["Profit"])
if not category_profit.empty:
    fig_category_profit = px.bar(
        category_profit,
        x="Category",
        y="Profit",
        title="Profit by Category",
        text_auto=".2s"
    )
    fig_category_profit.update_layout(xaxis_title="Category", yaxis_title="Profit")
    category_col2.plotly_chart(fig_category_profit, use_container_width=True)

# ---------------------------------------------------------
# Sub-category analysis
# ---------------------------------------------------------
st.subheader("📦 Sub-Category Performance")

sub_col1, sub_col2 = st.columns(2)

subcategory_sales = aggregate_data(filtered_df, "Sub-Category", ["Sales"])
if not subcategory_sales.empty:
    fig_sub_sales = px.bar(
        subcategory_sales.head(15),
        x="Sales",
        y="Sub-Category",
        orientation="h",
        title="Top Sub-Categories by Sales",
        text_auto=".2s"
    )
    fig_sub_sales.update_layout(yaxis={"categoryorder": "total ascending"})
    sub_col1.plotly_chart(fig_sub_sales, use_container_width=True)

subcategory_profit = aggregate_data(filtered_df, "Sub-Category", ["Profit"])
if not subcategory_profit.empty:
    fig_sub_profit = px.bar(
        subcategory_profit.sort_values("Profit", ascending=True),
        x="Profit",
        y="Sub-Category",
        orientation="h",
        title="Profit by Sub-Category",
        text_auto=".2s"
    )
    fig_sub_profit.update_layout(yaxis={"categoryorder": "total ascending"})
    sub_col2.plotly_chart(fig_sub_profit, use_container_width=True)

# ---------------------------------------------------------
# Top 5 customers by sales
# ---------------------------------------------------------
st.subheader("🏆 Top 5 Customers by Sales")

if "Customer Name" in filtered_df.columns and "Sales" in filtered_df.columns:
    aggregation_dict = {"Sales": "sum"}
    if "Profit" in filtered_df.columns:
        aggregation_dict["Profit"] = "sum"
    if "Order ID" in filtered_df.columns:
        aggregation_dict["Order ID"] = "nunique"

    top_customers = (
        filtered_df.groupby("Customer Name", as_index=False)
        .agg(aggregation_dict)
        .rename(columns={"Order ID": "Number of Orders"})
        .sort_values("Sales", ascending=False)
        .head(5)
    )

    table_col, chart_col = st.columns(2)

    with table_col:
        st.dataframe(top_customers, use_container_width=True)

    with chart_col:
        fig_top_customers = px.bar(
            top_customers,
            x="Sales",
            y="Customer Name",
            orientation="h",
            title="Top 5 Customers by Sales",
            text_auto=".2s"
        )
        fig_top_customers.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig_top_customers, use_container_width=True)

# ---------------------------------------------------------
# Segment-wise sales and profit
# ---------------------------------------------------------
st.subheader("👥 Segment-wise Sales and Profit")

if "Segment" in filtered_df.columns and {"Sales", "Profit"}.issubset(filtered_df.columns):
    segment_performance = (
        filtered_df.groupby("Segment", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=False)
    )

    segment_melted = segment_performance.melt(
        id_vars="Segment",
        value_vars=["Sales", "Profit"],
        var_name="Metric",
        value_name="Value"
    )

    fig_segment = px.bar(
        segment_melted,
        x="Segment",
        y="Value",
        color="Metric",
        barmode="group",
        title="Segment-wise Sales and Profit",
        text_auto=".2s"
    )
    st.plotly_chart(fig_segment, use_container_width=True)

# ---------------------------------------------------------
# Monthly trends
# ---------------------------------------------------------
if "Order Date" in filtered_df.columns and {"Sales", "Profit"}.issubset(filtered_df.columns):
    st.subheader("📈 Monthly Sales and Profit Trends")

    monthly_data = (
        filtered_df.dropna(subset=["Order Date"])
        .set_index("Order Date")
        .resample("MS")[["Sales", "Profit"]]
        .sum()
        .reset_index()
    )

    trend_col1, trend_col2 = st.columns(2)

    fig_monthly_sales = px.line(
        monthly_data,
        x="Order Date",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )
    fig_monthly_sales.update_layout(xaxis_title="Month", yaxis_title="Sales")
    trend_col1.plotly_chart(fig_monthly_sales, use_container_width=True)

    fig_monthly_profit = px.line(
        monthly_data,
        x="Order Date",
        y="Profit",
        markers=True,
        title="Monthly Profit Trend"
    )
    fig_monthly_profit.update_layout(xaxis_title="Month", yaxis_title="Profit")
    trend_col2.plotly_chart(fig_monthly_profit, use_container_width=True)

# ---------------------------------------------------------
# Category-wise profitability analysis
# ---------------------------------------------------------
st.subheader("💰 Category-wise Profitability Analysis")

if {"Category", "Sales", "Profit"}.issubset(filtered_df.columns):
    profitability = (
        filtered_df.groupby("Category", as_index=False)[["Sales", "Profit"]]
        .sum()
    )
    profitability["Profit Margin"] = profitability["Profit"] / profitability["Sales"]

    fig_profitability = px.bar(
        profitability,
        x="Category",
        y="Profit Margin",
        title="Profit Margin by Category",
        text=profitability["Profit Margin"].apply(lambda x: f"{x:.2%}")
    )
    fig_profitability.update_layout(yaxis_tickformat=".0%")
    st.plotly_chart(fig_profitability, use_container_width=True)

# ---------------------------------------------------------
# Loss-making analysis
# ---------------------------------------------------------
st.subheader("⚠️ Loss-making Analysis")

if {"Sub-Category", "Profit"}.issubset(filtered_df.columns):
    loss_subcategories = (
        filtered_df.groupby("Sub-Category", as_index=False)["Profit"]
        .sum()
        .sort_values("Profit", ascending=True)
    )
    loss_subcategories = loss_subcategories[loss_subcategories["Profit"] < 0]

    if not loss_subcategories.empty:
        st.warning("The following sub-categories are loss-making after applying the selected filters:")
        st.dataframe(loss_subcategories, use_container_width=True)
    else:
        st.success("No loss-making sub-categories found for the selected filters.")

# ---------------------------------------------------------
# Filtered data table and download
# ---------------------------------------------------------
with st.expander("View Filtered Data"):
    st.dataframe(filtered_df, use_container_width=True)

csv_data = create_download_csv(filtered_df)
st.download_button(
    label="⬇️ Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_superstore_data.csv",
    mime="text/csv"
)

# ---------------------------------------------------------
# Business insights
# ---------------------------------------------------------
st.divider()
st.subheader("🧠 Automated Business Insights")

insights = []

if {"Region", "Sales"}.issubset(filtered_df.columns):
    best_region = filtered_df.groupby("Region")["Sales"].sum().idxmax()
    best_region_sales = filtered_df.groupby("Region")["Sales"].sum().max()
    insights.append(f"**Best-performing region by sales:** {best_region} with {format_currency(best_region_sales)} in sales.")

if {"Category", "Profit"}.issubset(filtered_df.columns):
    most_profitable_category = filtered_df.groupby("Category")["Profit"].sum().idxmax()
    category_profit = filtered_df.groupby("Category")["Profit"].sum().max()
    insights.append(f"**Most profitable category:** {most_profitable_category} with {format_currency(category_profit)} in profit.")

if {"Sub-Category", "Sales"}.issubset(filtered_df.columns):
    highest_sales_subcategory = filtered_df.groupby("Sub-Category")["Sales"].sum().idxmax()
    subcategory_sales_value = filtered_df.groupby("Sub-Category")["Sales"].sum().max()
    insights.append(f"**Highest sales sub-category:** {highest_sales_subcategory} with {format_currency(subcategory_sales_value)} in sales.")

if {"Customer Name", "Sales"}.issubset(filtered_df.columns):
    top_customer = filtered_df.groupby("Customer Name")["Sales"].sum().idxmax()
    customer_sales = filtered_df.groupby("Customer Name")["Sales"].sum().max()
    insights.append(f"**Top customer by sales:** {top_customer} with {format_currency(customer_sales)} in sales.")

if {"Sub-Category", "Profit"}.issubset(filtered_df.columns):
    sub_profit = filtered_df.groupby("Sub-Category")["Profit"].sum()
    negative_subcategories = sub_profit[sub_profit < 0].sort_values()
    if not negative_subcategories.empty:
        worst_subcategory = negative_subcategories.index[0]
        worst_profit = negative_subcategories.iloc[0]
        insights.append(f"**Loss-making sub-category:** {worst_subcategory} generated {format_currency(worst_profit)} profit, indicating a business loss.")

if insights:
    for insight in insights:
        st.markdown(f"- {insight}")
else:
    st.info("Not enough columns are available to generate automated insights.")

st.caption("Dashboard built with Streamlit, Pandas, and Plotly Express.")
