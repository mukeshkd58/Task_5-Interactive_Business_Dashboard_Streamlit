# Task 05: Interactive Business Dashboard in Streamlit

## Project Title
**Global Superstore Business Performance Dashboard**

## Task Objective
The objective of this project is to develop an interactive Business Intelligence dashboard using **Streamlit** for analyzing sales, profit, customer contribution, category performance, sub-category performance, regional performance, and segment-wise business performance using the Global Superstore dataset.

The dashboard helps business users:

- Monitor key performance indicators
- Identify profitable and loss-making areas
- Analyze sales and profit by region, category, and sub-category
- Understand customer contribution
- Make data-driven business decisions

## Dataset Description
Dataset used: **Global Superstore Dataset**

File used in this project:

```python
import pandas as pd
df = pd.read_csv("superstore.csv")
```

The dataset contains **51,290 rows** and **27 original columns**.

Important columns include:

- `Order Date`: Date when the order was placed
- `Ship Date`: Date when the order was shipped
- `Customer Name`: Customer name
- `Segment`: Customer segment
- `Region`: Sales region
- `Category`: Product category
- `Sub-Category`: Product sub-category
- `Sales`: Revenue generated from order line
- `Profit`: Profit or loss generated from order line
- `Quantity`: Number of units sold
- `Discount`: Discount applied to the order

## Tools and Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly Express
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Project Structure

```txt
Task_05_Interactive_Business_Dashboard_Streamlit/
│
├── superstore.csv
├── app.py
├── Task_05_Interactive_Business_Dashboard_Streamlit.ipynb
├── README.md
└── requirements.txt
```

## Data Cleaning Steps

The following data cleaning and preprocessing steps were performed:

1. Loaded the dataset using Pandas.
2. Inspected the dataset using:
   - `df.head()`
   - `df.info()`
   - `df.describe()`
   - `df.shape`
   - `df.columns`
   - `df.isnull().sum()`
3. Cleaned column names using:
   ```python
   df.columns = df.columns.str.strip()
   ```
4. Standardized column names such as:
   - `Order.Date` to `Order Date`
   - `Ship.Date` to `Ship Date`
   - `Customer.Name` to `Customer Name`
   - `Sub.Category` to `Sub-Category`
5. Removed duplicate rows.
6. Checked missing values.
7. Converted `Order Date` and `Ship Date` into datetime format.
8. Converted `Sales`, `Profit`, `Quantity`, `Discount`, and `Shipping Cost` into numeric format.
9. Created time-based columns:
   - Year
   - Month
   - Month Name
   - Quarter
10. Checked negative profit values.
11. Explained that negative profit represents business loss.

## Dashboard Features

The Streamlit dashboard includes:

- Dashboard title and business description
- Sidebar filters
  - Region
  - Category
  - Sub-Category
  - Segment
  - Year
- KPI cards using `st.metric()`
- Interactive Plotly visualizations
- Top 5 customers by sales table and chart
- Filtered data table
- CSV download button
- Automated business insights

## KPIs Included

The dashboard displays the following KPIs:

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Average Profit Margin
- Total Quantity Sold

## Exploratory Data Analysis Summary

Main EDA analysis included:

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Sales by Region
- Profit by Region
- Sales by Category
- Profit by Category
- Sales by Sub-Category
- Profit by Sub-Category
- Top 5 Customers by Sales
- Top 5 Customers by Profit
- Monthly Sales Trend
- Monthly Profit Trend
- Segment-wise Sales and Profit
- Category and Sub-Category performance comparison
- Loss-making sub-category analysis

## Key Business Results

Based on the full dataset:

| Metric | Value |
|---|---:|
| Total Sales | $12,642,905 |
| Total Profit | $1,467,457.29 |
| Total Orders | 25,035 |
| Total Customers | 4,873 |
| Total Quantity Sold | 178,312 |
| Profit Margin | 11.61% |
| Date Range | 2011-01-01 to 2014-12-31 |

## Business Insights

- The **Central** region generated the highest sales.
- The **Central** region generated the highest profit.
- **Technology** was the highest sales category.
- **Technology** was the most profitable category.
- **Phones** was the highest sales sub-category.
- **Tom Ashbrook** was the top customer by sales.
- **Tamara Chand** was the top customer by profit.
- **Tables** was the major loss-making sub-category in the complete dataset.
- Negative profit values represent loss-making transactions and require business attention.

## Dashboard Evaluation

This project is a Business Intelligence dashboarding task, not a predictive machine learning problem.

Therefore, no machine learning model is required.

Instead, the dashboard is evaluated using:

- Correct KPI calculations
- Accurate aggregation of sales and profit
- Proper filter functionality
- Clear visual storytelling
- Business usability
- Data quality validation
- Dynamic dashboard interactivity

## How to Run the Streamlit App Locally

### Step 1: Clone or download this repository

```bash
git clone https://github.com/mukeshkd58/Task_05_Interactive_Business_Dashboard_Streamlit.git
cd Task_05_Interactive_Business_Dashboard_Streamlit
```

### Step 2: Install required libraries

```bash
pip install -r requirements.txt
```

### Step 3: Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Requirements

Main libraries required:

```txt
pandas
numpy
matplotlib
seaborn
plotly
streamlit
```

## GitHub Upload Commands

Use the following Git Bash commands:

```bash
git init
git add .
git commit -m "Complete Task 5 Interactive Business Dashboard in Streamlit"
git branch -M main
git remote add origin https://github.com/mukeshkd58/Task_05_Interactive_Business_Dashboard_Streamlit.git
git push -u origin main
```

## Final Conclusion
This project successfully builds a professional Streamlit BI dashboard for the Global Superstore dataset. The dashboard allows business users to interactively monitor sales, profit, orders, customers, product categories, regions, segments, and customer contribution. It also identifies loss-making areas such as the Tables sub-category and provides automated business insights for data-driven decision-making.
