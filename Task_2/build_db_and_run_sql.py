
import sqlite3
import pandas as pd
from pathlib import Path

# -------------------------------------------------
# PATH SETUP
# -------------------------------------------------

BASE = Path(__file__).parent
CSV = BASE / "data" / "cleaned_sales_data.csv"
DB = BASE / "eda.db"
SQL_FILE = BASE / "sql" / "business_queries.sql"
OUT = BASE / "sql" / "results"

OUT.mkdir(parents=True, exist_ok=True)
SQL_FILE.parent.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# LOAD DATA
# -------------------------------------------------

df = pd.read_csv(CSV)

print("Dataset loaded successfully!")
print("Original shape:", df.shape)

# -------------------------------------------------
# DATA PREPROCESSING
# -------------------------------------------------

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Generate date columns
df["Order_Year"] = df["Order_Date"].dt.year
df["Order_Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.strftime("%B")
df["Quarter"] = "Q" + df["Order_Date"].dt.quarter.astype(str)
df["Weekday"] = df["Order_Date"].dt.day_name()
df["Is_Weekend"] = (
    df["Order_Date"].dt.dayofweek >= 5
).astype(int)

# Age imputation
df["Age_Imputed"] = df["Age"].fillna(df["Age"].median())

# -------------------------------------------------
# BUILD DIMENSION TABLES
# -------------------------------------------------

# Product Dimension
dim_product = (
    df[["Product", "Category"]]
    .drop_duplicates()
    .sort_values("Product")
    .reset_index(drop=True)
)

dim_product.insert(0, "product_id", range(1, len(dim_product) + 1))
dim_product.columns = ["product_id", "product", "category"]

# City Dimension
dim_city = pd.DataFrame({
    "city": sorted(df["City"].dropna().unique())
})

dim_city.insert(0, "city_id", range(1, len(dim_city) + 1))

# Date Dimension
dim_date = (
    df[[
        "Order_Date",
        "Order_Year",
        "Order_Month",
        "Month_Name",
        "Quarter",
        "Weekday",
        "Is_Weekend"
    ]]
    .drop_duplicates()
    .sort_values("Order_Date")
    .reset_index(drop=True)
)

dim_date.columns = [
    "date",
    "year",
    "month",
    "month_name",
    "quarter",
    "weekday",
    "is_weekend"
]

dim_date["date"] = dim_date["date"].dt.strftime("%Y-%m-%d")

# -------------------------------------------------
# BUILD FACT TABLE
# -------------------------------------------------

fact = (
    df.merge(
        dim_product,
        left_on=["Product", "Category"],
        right_on=["product", "category"],
        how="left"
    )
    .merge(
        dim_city,
        left_on="City",
        right_on="city",
        how="left"
    )
)

fact = fact.rename(columns={
    "Order_ID": "order_id",
    "Order_Date": "order_date",
    "Customer_ID": "customer_id",
    "Age": "age",
    "Age_Imputed": "age_imputed",
    "Gender": "gender",
    "Quantity": "quantity",
    "Unit_Price": "unit_price",
    "Total_Sales": "total_sales"
})

fact["order_date"] = pd.to_datetime(
    fact["order_date"]
).dt.strftime("%Y-%m-%d")

fact["age_imputed"] = fact["age_imputed"].astype(int)

fact = fact[[
    "order_id",
    "order_date",
    "customer_id",
    "age",
    "age_imputed",
    "gender",
    "city_id",
    "product_id",
    "quantity",
    "unit_price",
    "total_sales"
]]

assert len(fact) == len(df), "Row count changed!"

# -------------------------------------------------
# CREATE SQLITE DATABASE
# -------------------------------------------------

if DB.exists():
    DB.unlink()

con = sqlite3.connect(DB)

dim_product.to_sql(
    "dim_product", con, index=False
)

dim_city.to_sql(
    "dim_city", con, index=False
)

dim_date.to_sql(
    "dim_date", con, index=False
)

fact.to_sql(
    "fact_orders", con, index=False
)

# Create indexes
con.execute(
    "CREATE INDEX ix_fact_date ON fact_orders(order_date)"
)

con.execute(
    "CREATE INDEX ix_fact_product ON fact_orders(product_id)"
)

con.commit()

print("\nStar Schema created successfully!")

# -------------------------------------------------
# VERIFY DATABASE
# -------------------------------------------------

tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table'",
    con
)

print("\nDatabase Tables:")
print(tables)

for table in [
    "dim_product",
    "dim_city",
    "dim_date",
    "fact_orders"
]:
    count = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}",
        con
    )
    print(table, ":", count.iloc[0, 0], "rows")

con.close()

print("\nDatabase saved at:", DB)
print("Task 2 Step 1 completed!")
# -------------------------------------------------
# RUN BUSINESS SQL QUERIES AND EXPORT RESULTS
# -------------------------------------------------

import re

con = sqlite3.connect(DB)

sql_text = SQL_FILE.read_text(encoding="utf-8")

# Find all query sections
matches = list(
    re.finditer(r"(?m)^-- (Q\d+):\s*(.*)$", sql_text)
)

md = [
    "# SQL Business Analysis Results\n",
    "Database: SQLite Star Schema\n",
    "Tables: fact_orders, dim_product, dim_city, dim_date\n"
]

for i, match in enumerate(matches):

    name = match.group(1)
    question = match.group(2).strip()

    start = match.end()
    end = (
        matches[i + 1].start()
        if i + 1 < len(matches)
        else len(sql_text)
    )

    body = sql_text[start:end]

    # Remove SQL comments
    sql = "\n".join(
        line for line in body.splitlines()
        if not line.strip().startswith("--")
    ).strip()

    if not sql:
        continue

    # Execute query
    result = pd.read_sql_query(sql, con)

    # Export CSV
    result.to_csv(
        OUT / f"{name}.csv",
        index=False
    )

    # Add results to Markdown report
    md.append(f"\n## {name}: {question}\n")
    md.append("```sql\n" + sql + "\n```\n")
    md.append(result.to_string(index=False) + "\n")

    print(f"{name}: {len(result)} rows exported")

con.close()

# Save final report
(BASE / "sql" / "sql_results.md").write_text(
    "\n".join(md),
    encoding="utf-8"
)

print("\nAll SQL queries executed successfully!")
print("CSV results saved in:", OUT)
print("SQL report saved successfully!")