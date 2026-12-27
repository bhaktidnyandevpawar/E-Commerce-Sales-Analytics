# E-Commerce Sales Analytics & Business Intelligence Dashboard

**WeIntern Data Science Internship – Week 1 Assignment**

An end-to-end Data Science and Business Intelligence project focused on cleaning, analyzing, and visualizing e-commerce sales data to identify business patterns and generate meaningful insights.

## 1. Project Objective

The objective of this project is to develop practical skills in data cleaning, exploratory data analysis (EDA), business KPI calculation, data visualization, and reporting.

The project transforms raw e-commerce transaction data into a structured dataset and an interactive dashboard that helps understand sales performance, order status, product performance, and customer purchasing patterns.

## 2. Dataset Overview

- **Dataset:** Messy E-Commerce Sales Data
- **Source:** Kaggle
- **Original records:** 103
- **Final cleaned records:** 100
- **Columns:** 11

The dataset contains customer details, product information, order dates, quantities, prices, payment methods, order statuses, and transaction totals.

**Dataset source:**  
https://www.kaggle.com/datasets/kandeeldev/messy-ecommerce-sales-data

## 3. Data Cleaning and Preprocessing

The raw dataset was inspected to identify missing values, duplicate records, inconsistent formats, and invalid numerical values.

### Cleaning Activities

1. Inspected the raw dataset and checked data types.
2. Standardized column names and category values.
3. Identified and investigated duplicate records and repeated order IDs.
4. Removed identified duplicate records after reviewing the available information.
5. Converted inconsistent price formats into numeric values where possible.
6. Identified and handled invalid quantity, price, and total values.
7. Converted order dates into a consistent date format.
8. Retained unrecoverable missing values instead of making unsupported assumptions.
9. Exported the cleaned dataset for further analysis.

### Missing Value Analysis

The following missing values remained in the final cleaned dataset:

| Column | Missing Values | Percentage |
|---|---:|---:|
| Order_Date | 1 | 1% |
| Quantity | 8 | 8% |
| Price | 8 | 8% |
| Total | 17 | 17% |
| **Total** | **34** | **3.09%** |

*Percentages in individual rows are calculated against 100 records. The overall percentage is calculated against 1,100 cells (100 records × 11 columns).



### Final Data Quality Verification

| Validation | Final Result |
|---|---:|
| Cleaned records | 100 |
| Columns | 11 |
| Duplicate rows | 0 |
| Invalid quantity values | 0 |
| Invalid price values | 0 |
| Invalid total values | 0 |
| Total missing cells | 34 |

**Data quality note:** Some missing values remain because the original information could not be reliably recovered. These values were documented rather than automatically replaced with zero.

The detailed cleaning decisions are recorded in `reports/data_cleaning_log.csv`.

## 4. Exploratory Data Analysis and Business KPIs

The cleaned dataset was analyzed to understand overall transaction performance, order quantities, and product and category performance.

### Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Recorded Revenue | ₹1,29,242.92 |
| Total Orders | 100 |
| Recorded Revenue per Unique Order | ₹1,292.43 |
| Total Units Ordered | 282 |
| Top-Selling Category by Revenue | Books |
| Top Revenue-Generating Product | Shoes |

### KPI Calculation Notes

- Total recorded revenue is calculated using available transaction totals across all order statuses.
- Recorded Revenue per Unique Order is total recorded revenue divided by 100 unique orders.
- Missing transaction totals are excluded from revenue calculations.
- Total Units Ordered includes all order statuses and should not be interpreted as units successfully sold or delivered.

## 5. Important Business Insights

The analysis produced the following observations:

1. **Order distribution:** Returned orders represent the largest order-status group, with 27 orders.
2. **Delivery performance:** Only 11 out of 100 orders are marked as delivered, giving an observed delivery rate of 11%.
3. **Order processing:** There are 25 processing orders and 22 shipped orders.
4. **Cancellations:** 15 orders are cancelled, which should be considered when evaluating order fulfilment.
5. **Category performance:** Books is the leading category by recorded revenue in the complete dataset.
6. **Product performance:** Shoes is the top revenue-generating product in the complete dataset.
7. **Customer insights:** The highest known delivered revenue is associated with Customer_112 (₹3,008.52), followed by Customer_128 (₹2,696.07) and Customer_179 (₹2,606.01).
8. **Repeat customer observation:** No repeat customers were identified among the 11 delivered customers in this dataset.

### Monthly Trend Interpretation

November 2024 recorded the highest known delivered revenue, at ₹3,582.33, among the analyzed months.

This may indicate a stronger revenue period in the available delivered-order records. However, missing transaction totals and the limited number of delivered orders mean that this trend should be interpreted cautiously. It is not sufficient evidence of a seasonal sales pattern.

## 6. Data Visualizations and Interpretations

The project includes multiple visualizations to support business analysis.

| Visualization | Purpose and Interpretation |
|---|---|
| Order Status Distribution | Compares delivered, shipped, processing, returned, and cancelled orders. It highlights the high proportion of orders not marked as delivered. |
| Monthly Sales Trend | Shows changes in known delivered revenue over time and helps identify higher and lower revenue periods. |
| Top-Selling Products | Compares product performance and helps identify products contributing strongly to the selected sales metric. |
| Top 5 Customers | Highlights customers with the highest known delivered revenue. |

All visualizations are designed with chart titles, labels, and readable layouts.

### Generated Charts

- [Monthly Sales Trend](outputs/charts/monthly_sales_trend.png)
- [Order Status Distribution](outputs/charts/order_status_distribution.png)
- [Top 5 Customers](outputs/charts/top_5_customers.png)
- [Top-Selling Products](outputs/charts/top_selling_products.png)

## 7. Interactive Business Dashboard

The Streamlit dashboard allows users to explore the dataset through business KPIs, charts, filters, and detailed order records.

### Dashboard KPIs

| Metric | Result |
|---|---:|
| Total Orders | 100 |
| Delivered Orders | 11 |
| Delivery Rate | 11.00% |
| Known Delivered Revenue | ₹13,006.70 |
| Delivered Orders with Known Revenue | 9 of 11 |

**Revenue note:** Known delivered revenue includes recorded totals from delivered orders only. Two delivered orders have missing revenue values, so ₹13,006.70 is not a complete delivered-revenue estimate.

### Dashboard Features

- Business KPI cards
- Monthly delivered revenue trend
- Order status distribution
- Top products by delivered quantity
- Top five customers by known delivered revenue
- Date range filtering
- Product category filtering
- Order status filtering
- Detailed order records
- Download filtered records as CSV

### Dashboard Screenshots

**Main Dashboard**

![Main Dashboard](screenshots/dashboard.png)

**Dashboard Charts**

![Dashboard Charts](screenshots/dashboard2.png)

**Detailed Order Records**

![Dashboard Records](screenshots/dashboard3.png)

## 8. Technology Stack

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn, Plotly
- **Dashboard Development:** Streamlit
- **Development Environment:** Jupyter Notebook, VS Code

## 9. Project Structure

```text
E-Commerce-Sales-Analytics/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   └── week1_analysis.ipynb
│
├── outputs/
│   ├── charts/
│   └── dashboard/
│
├── reports/
│   ├── data_cleaning_log.csv
│   └── final_report.pdf
│
└── screenshots/
    ├── dashboard.png
    ├── dashboard2.png
    ├── dashboard3.png
    ├── data_cleaning.png
    └── KPI_summary.png
```

## 10. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/bhaktidnyandevpawar/E-Commerce-Sales-Analytics.git
cd E-Commerce-Sales-Analytics
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/week1_analysis.ipynb` and run the notebook cells to review the data cleaning and analysis workflow.

### Step 6: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 11. Business Recommendations

Based on the available dataset:

1. Investigate the high number of returned orders to identify possible product or fulfilment issues.
2. Review processing and shipped orders to understand delivery delays.
3. Monitor cancellation patterns to identify possible improvements in the ordering process.
4. Track product and category performance to support inventory planning.
5. Monitor customer purchasing patterns and encourage repeat purchases.
6. Improve transaction data collection to reduce missing order totals and improve revenue reporting.

These recommendations are based on the observed records and should be validated with a larger and more complete dataset before business decisions are made.

## 12. Limitations

- The dataset contains only 100 cleaned records, so findings may not represent the wider e-commerce market.
- Some transaction totals, quantities, prices, and dates remain missing.
- Two delivered orders have missing transaction totals.
- Monthly revenue analysis uses available delivered-order totals only.
- The dataset does not contain location information, so geographical sales analysis is not possible.
- The observed delivery rate is based on the supplied dataset and should not be treated as a general industry benchmark.

## 13. Project Deliverables

The repository includes:

- Raw and cleaned datasets
- Data cleaning and analysis notebook
- Data cleaning log
- Generated charts
- Interactive Streamlit dashboard
- Dashboard screenshots
- Final project report
- README documentation
- Requirements file

## 14. Final Conclusion

This Week 1 project provided practical experience in data quality assessment, data cleaning, exploratory data analysis, KPI calculation, visualization, and dashboard development.

The final output converts an initially inconsistent e-commerce dataset into a structured analytical resource and an interactive dashboard. The project also demonstrates the importance of documenting data quality issues and interpreting business metrics carefully rather than making unsupported assumptions.

## Project Report

The complete report includes the dataset overview, cleaning process, KPI analysis, business observations, visualizations, recommendations, and limitations.

[View Final Project Report](reports/final_report.pdf)

## Author

**Bhakti Pawar**

Computer Engineering Student | Python | Data Science | Business Intelligence

GitHub: https://github.com/bhaktidnyandevpawar