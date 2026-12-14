# E-Commerce Sales & Customer Analytics

An end-to-end data analytics project that explores e-commerce transactions, identifies sales trends, analyzes customer purchasing behavior, and segments customers using RFM analysis.

## Project Overview

This project analyzes the Online Retail dataset to uncover meaningful business insights through data cleaning, exploratory data analysis, SQL queries, customer segmentation, and an interactive Streamlit dashboard.

## Dashboard Preview

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard_overview.png)

### Country-wise Net Revenue
![Country-wise Net Revenue](screenshots/country_revenue.png)

### Sales vs Returns
![Sales vs Returns](screenshots/sales_returns.png)

## Tech Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Database:** SQL, SQLite
- **Dashboard:** Streamlit
- **Environment:** Jupyter Notebook

## Project Workflow

1. Data understanding and exploration
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature engineering
5. SQL-based analysis
6. RFM customer segmentation
7. Interactive dashboard development

## Key Business Insights

- Analyzed over 536,000 cleaned transaction records.
- Generated approximately £9.75 million in net revenue.
- Identified monthly and country-wise sales trends.
- Analyzed customer purchasing patterns.
- Segmented 4,339 customers using RFM analysis.
- Identified 902 Champions customers.

## Project Structure

```text
Ecommerce_Sales_Analytics/
│
├── dashboard/
│   └── app.py
├── notebooks/
│   └── 01_data_understanding.ipynb
├── data/
│   ├── raw/
│   └── processed/
├── sql_database/
├── visualizations/
├── screenshots/
├── .gitignore
├── requirements.txt
└── README.md
```

## Run the Dashboard Locally

1. Clone this repository:

```bash
git clone https://github.com/Bhavanadeokar46/ecommerce-sales-customer-analytics.git
```
s
2. Navigate to the project folder:

```bash
cd Ecommerce_Sales_Analytics
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit dashboard:

```bash
streamlit run dashboard/app.py
```

**Note:** The raw dataset, processed CSV files, and SQLite database are excluded from GitHub. You will need to obtain the dataset and generate the required local files before running the complete project.

## Dataset

Source: UCI Machine Learning Repository – Online Retail Dataset.

## Project Objective

To demonstrate practical skills in data analytics, Python programming, SQL, customer segmentation, data visualization, and dashboard development.

## Author

**Bhavana Deokar**

B.Tech – Artificial Intelligence & Data Science
