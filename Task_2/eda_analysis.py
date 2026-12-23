import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------------------
# PATH SETUP
# -----------------------------------------

BASE = Path(__file__).parent

CSV = BASE / "data" / "cleaned_sales_data.csv"
FIGURES = BASE / "figures"
REPORT = BASE / "EDA_report.md"

FIGURES.mkdir(exist_ok=True)

# -----------------------------------------
# LOAD DATA
# -----------------------------------------

df = pd.read_csv(CSV)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("\nDATASET OVERVIEW")
print("-------------------------")

print("Rows and Columns:", df.shape)
print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# -----------------------------------------
# MISSING VALUES ANALYSIS
# -----------------------------------------

print("\nMISSING VALUES")
print("-------------------------")

missing = df.isnull().sum()
print(missing)

# -----------------------------------------
# DESCRIPTIVE STATISTICS
# -----------------------------------------

print("\nDESCRIPTIVE STATISTICS")
print("-------------------------")

print(df.describe())

# -----------------------------------------
# SALES ANALYSIS
# -----------------------------------------

total_sales = df["Total_Sales"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_sales = df["Total_Sales"].mean()

print("\nKEY BUSINESS METRICS")
print("-------------------------")

print("Total Sales:", round(total_sales, 2))
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Average Sales:", round(average_sales, 2))

# -----------------------------------------
# CATEGORY-WISE SALES
# -----------------------------------------

category_sales = (
    df.groupby("Category")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(9, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "category_sales.png")
plt.close()

# -----------------------------------------
# CITY-WISE SALES
# -----------------------------------------

city_sales = (
    df.groupby("City")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(9, 5))
city_sales.plot(kind="bar")
plt.title("City-wise Sales")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "city_sales.png")
plt.close()

# -----------------------------------------
# MONTHLY SALES TREND
# -----------------------------------------

df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["Total_Sales"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(11, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig(FIGURES / "monthly_sales.png")
plt.close()

# -----------------------------------------
# GENDER-WISE SALES
# -----------------------------------------

gender_sales = (
    df.groupby("Gender")["Total_Sales"]
    .sum()
)

plt.figure(figsize=(7, 5))
gender_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Gender-wise Sales Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(FIGURES / "gender_sales.png")
plt.close()

# -----------------------------------------
# TOP 10 PRODUCTS
# -----------------------------------------

product_sales = (
    df.groupby("Product")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar")
plt.title("Top Products by Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "top_products.png")
plt.close()

# -----------------------------------------
# AGE DISTRIBUTION
# -----------------------------------------

plt.figure(figsize=(8, 5))
df["Age"].dropna().plot(
    kind="hist",
    bins=15,
    edgecolor="black"
)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(FIGURES / "age_distribution.png")
plt.close()

# -----------------------------------------
# GENERATE EDA REPORT
# -----------------------------------------

report = f"""
# Exploratory Data Analysis Report

## 1. Dataset Overview

- Total Records: {len(df)}
- Total Columns: {len(df.columns)}
- Total Orders: {total_orders}

## 2. Business Metrics

- Total Sales: {total_sales:,.2f}
- Total Quantity Sold: {total_quantity:,}
- Average Sales per Record: {average_sales:,.2f}

## 3. Missing Values

{missing.to_string()}

## 4. Descriptive Statistics

{df.describe().to_string()}

## 5. Category-wise Sales

{category_sales.to_string()}

## 6. City-wise Sales

{city_sales.to_string()}

## 7. Monthly Sales

{monthly_sales.to_string()}

## 8. Gender-wise Sales

{gender_sales.to_string()}

## 9. Top Products

{product_sales.to_string()}

## 10. Conclusion

The analysis examines sales performance across
categories, cities, products, months and customer
demographics.

The generated charts provide visual insights into
business performance and customer purchasing patterns.
"""

REPORT.write_text(report, encoding="utf-8")

print("\nEDA ANALYSIS COMPLETED!")
print("Graphs saved in:", FIGURES)
print("Report saved at:", REPORT)