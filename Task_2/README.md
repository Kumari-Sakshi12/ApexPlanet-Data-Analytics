# ApexPlanet Data Analytics Internship – Task 2
## Exploratory Data Analysis and Business Intelligence

1. Project Overview
This project focuses on analyzing sales data using Python, SQL, and data visualization techniques to identify business trends and generate meaningful business insights.

2. Project Objectives
- Analyze overall sales performance.
- Identify top-performing products and categories.
- Understand city-wise and monthly sales trends.
- Analyze customer demographics.
- Generate business insights using SQL queries.
- Create a business intelligence dashboard mockup.

3. Tools and Technologies
- Python
- Pandas
- Matplotlib
- SQL
- SQLite
- PowerPoint
- Visual Studio Code

 4. Folder Structure

`text
Task_2/
│
├── data/
│   └── cleaned_sales_data.csv
│
├── sql/
│   ├── business_queries.sql
│   ├── sql_results.md
│   └── results/
│       ├── Q1.csv
│       ├── Q2.csv
│       ├── Q3.csv
│       ├── Q4.csv
│       ├── Q5.csv
│       ├── Q6.csv
│       ├── Q7.csv
│       ├── Q8.csv
│       ├── Q9.csv
│       └── Q10.csv
│
├── figures/
│   ├── category_sales.png
│   ├── city_sales.png
│   ├── monthly_sales.png
│   ├── gender_sales.png
│   ├── top_products.png
│   └── age_distribution.png
│
├── 01_build_db_and_run_sql.py
├── 02_eda_analysis.py
├── 03_build_dashboard_mockup.py
├── eda.db
├── EDA_report.md
├── dashboard_mockup.pptx
└── README.md
```

5. Database Creation
A SQLite database named `eda.db` was created with the following tables:
- dim_product
- dim_city
- dim_date
- fact_orders

6. SQL Business Analysis
10 SQL queries were executed to analyze:
1. Total sales and orders
2. Category-wise sales
3. Product-wise sales
4. City-wise sales
5. Monthly sales trends
6. Quarterly sales
7. Gender-wise sales
8. Top 10 customers
9. Weekend vs weekday sales
10. Age-group sales

The query results are saved as CSV files inside `sql/results/`.

7. Exploratory Data Analysis
Python libraries Pandas and Matplotlib were used to perform EDA and generate six visualizations.

8. Dashboard Mockup
A PowerPoint dashboard was created to present sales KPIs, charts, and key business insights.

9. Conclusion
This project demonstrates the use of Python and SQL for data analysis, database management, visualization, and business decision-making.