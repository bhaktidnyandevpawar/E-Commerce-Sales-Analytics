# E-Commerce Sales Analytics & Business Intelligence Dashboard

A data analytics and business intelligence project that transforms messy e-commerce sales data into meaningful business insights through data cleaning, exploratory data analysis, KPI reporting, and an interactive Streamlit dashboard.

## Project Overview

This project analyzes an e-commerce sales dataset containing customer, product, order, payment, and transaction information.

The workflow includes:
- Data quality assessment and cleaning
- Missing value and invalid data handling
- Duplicate order investigation
- Exploratory data analysis (EDA)
- Business KPI calculation
- Monthly delivered revenue analysis
- Interactive dashboard development
- Filtered data export

## Business Dashboard

The Streamlit dashboard allows users to explore sales performance using interactive filters and visualizations.

### Key Performance Indicators

| Metric | Result |
|---|---:|
| Total Orders | 100 |
| Delivered Orders | 11 |
| Delivery Rate | 11.00% |
| Known Delivered Revenue | ₹13,006.70 |
| Delivered Orders with Known Revenue | 9 of 11 |

**Revenue note:** Known delivered revenue includes recorded totals from delivered orders only. Two delivered orders have missing revenue values, so the displayed amount is not a complete revenue estimate.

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

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook

## Project Structure

```text
Data-Science-Week1/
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
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Data-Science-Week1
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```bash
venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the interactive dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## Data Source

Dataset: Messy E-Commerce Sales Data

Source: Kaggle

https://www.kaggle.com/datasets/kandeeldev/messy-ecommerce-sales-data

## Analytical Approach

1. Inspected the raw dataset and identified data quality issues.
2. Standardized column names and product categories.
3. Investigated duplicate records and resolved identified duplicate orders.
4. Handled invalid numeric values and dates.
5. Retained unrecoverable values as missing rather than applying unsupported assumptions.
6. Created a final cleaned dataset.
7. Analyzed delivered orders and known revenue.
8. Developed business visualizations and an interactive dashboard.

## Important Business Considerations

- Revenue analysis focuses on delivered orders.
- Missing revenue values are not automatically replaced with zero.
- Suspicious transaction totals are retained and documented when the original discount or transaction details cannot be verified.
- Dashboard metrics respond to the selected filters.
- Results represent the supplied dataset and should not be interpreted as the performance of the entire e-commerce market.

## Author

**Bhakti Pawar**

Computer Engineering Student | Python | Data Science | Business Intelligence

GitHub: BhaktiDnyandevPawar