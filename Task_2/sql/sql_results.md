# SQL Business Analysis Results

Database: SQLite Star Schema

Tables: fact_orders, dim_product, dim_city, dim_date


## Q1: Total Sales and Orders

```sql
SELECT
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(total_sales), 2) AS total_revenue,
    ROUND(AVG(total_sales), 2) AS average_order_value
FROM fact_orders;
```

 total_orders  total_quantity  total_revenue  average_order_value
         1000            5435   139399439.65            139399.44


## Q2: Category-wise Sales

```sql
SELECT
    p.category,
    COUNT(*) AS total_orders,
    SUM(f.quantity) AS total_quantity,
    ROUND(SUM(f.total_sales), 2) AS total_sales
FROM fact_orders f
JOIN dim_product p
ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;
```

   category  total_orders  total_quantity  total_sales
Electronics           354            1978  50778581.70
  Education           178             977  25031689.40
    Grocery           153             826  22231711.28
  Furniture           159             855  21521561.48
    Fashion           156             799  19835895.79


## Q3: Product-wise Sales

```sql
SELECT
    p.product,
    p.category,
    SUM(f.quantity) AS units_sold,
    ROUND(SUM(f.total_sales), 2) AS revenue
FROM fact_orders f
JOIN dim_product p
ON f.product_id = p.product_id
GROUP BY p.product, p.category
ORDER BY revenue DESC;
```

product    category  units_sold     revenue
 Laptop Electronics         970 25443008.51
 Mobile Electronics        1008 25335573.19
   Book   Education         977 25031689.40
   Rice     Grocery         826 22231711.28
  Chair   Furniture         855 21521561.48
  Shoes     Fashion         799 19835895.79


## Q4: City-wise Sales

```sql
SELECT
    c.city,
    COUNT(*) AS total_orders,
    ROUND(SUM(f.total_sales), 2) AS total_revenue
FROM fact_orders f
JOIN dim_city c
ON f.city_id = c.city_id
GROUP BY c.city
ORDER BY total_revenue DESC;
```

     city  total_orders  total_revenue
    Patna           148    20826584.43
  Kolkata           133    18884349.57
Bengaluru           122    18773574.32
   Mumbai           131    18757050.17
Hyderabad           125    17166766.87
    Delhi           125    16097079.00
     Pune            99    14513175.90
     Gaya           117    14380859.39


## Q5: Monthly Sales Trend

```sql
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(SUM(f.total_sales), 2) AS monthly_sales
FROM fact_orders f
JOIN dim_date d
ON f.order_date = d.date
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;
```

 year  month month_name  monthly_sales
 2025      1    January    10096190.73
 2025      2   February    11511181.46
 2025      3      March    13059899.94
 2025      4      April    12222700.17
 2025      5        May    10984689.25
 2025      6       June    12912332.64
 2025      7       July    11746226.80
 2025      8     August     9448471.22
 2025      9  September     9179896.29
 2025     10    October    12500936.50
 2025     11   November    12627620.22
 2025     12   December    12299904.44
 2026      1    January      809389.99


## Q6: Quarterly Sales

```sql
SELECT
    d.year,
    d.quarter,
    ROUND(SUM(f.total_sales), 2) AS quarterly_sales
FROM fact_orders f
JOIN dim_date d
ON f.order_date = d.date
GROUP BY d.year, d.quarter
ORDER BY d.year, d.quarter;
```

 year quarter  quarterly_sales
 2025      Q1      34667272.13
 2025      Q2      36119722.06
 2025      Q3      30374594.31
 2025      Q4      37428461.16
 2026      Q1        809389.99


## Q7: Gender-wise Sales

```sql
SELECT
    gender,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_sales), 2) AS total_sales
FROM fact_orders
GROUP BY gender
ORDER BY total_sales DESC;
```

gender  total_orders  total_sales
  Male           511  72463550.63
Female           489  66935889.02


## Q8: Customer-wise Sales

```sql
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(total_sales), 2) AS total_spending
FROM fact_orders
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 10;
```

customer_id  total_orders  total_quantity  total_spending
   CUST9510             2              19       867333.24
   CUST6845             2              18       769479.75
   CUST6532             2              15       610981.74
   CUST6082             2              16       548416.39
   CUST3689             2              16       542484.08
   CUST3730             2              13       538633.97
   CUST4706             2              11       528036.44
   CUST9693             2              13       511421.86
   CUST7374             2              15       511309.40
   CUST2062             1              10       493677.50


## Q9: Weekend vs Weekday Sales

```sql
SELECT
    CASE
        WHEN d.is_weekend = 1 THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    COUNT(*) AS total_orders,
    ROUND(SUM(f.total_sales), 2) AS total_sales
FROM fact_orders f
JOIN dim_date d
ON f.order_date = d.date
GROUP BY day_type;
```

day_type  total_orders  total_sales
 Weekday           712 101028319.25
 Weekend           288  38371120.40


## Q10: Age Group-wise Sales

```sql
SELECT
    CASE
        WHEN age_imputed < 25 THEN 'Below 25'
        WHEN age_imputed BETWEEN 25 AND 40 THEN '25-40'
        WHEN age_imputed BETWEEN 41 AND 60 THEN '41-60'
        ELSE 'Above 60'
    END AS age_group,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_sales), 2) AS total_sales
FROM fact_orders
GROUP BY age_group
ORDER BY total_sales DESC;
```

age_group  total_orders  total_sales
    41-60           411  57212126.13
    25-40           337  45813653.97
 Below 25           147  21225484.12
 Above 60           105  15148175.43
