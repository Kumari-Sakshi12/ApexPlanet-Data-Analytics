-- Q1: Total Sales and Orders
SELECT
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(total_sales), 2) AS total_revenue,
    ROUND(AVG(total_sales), 2) AS average_order_value
FROM fact_orders;

-- Q2: Category-wise Sales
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

-- Q3: Product-wise Sales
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

-- Q4: City-wise Sales
SELECT
    c.city,
    COUNT(*) AS total_orders,
    ROUND(SUM(f.total_sales), 2) AS total_revenue
FROM fact_orders f
JOIN dim_city c
ON f.city_id = c.city_id
GROUP BY c.city
ORDER BY total_revenue DESC;

-- Q5: Monthly Sales Trend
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

-- Q6: Quarterly Sales
SELECT
    d.year,
    d.quarter,
    ROUND(SUM(f.total_sales), 2) AS quarterly_sales
FROM fact_orders f
JOIN dim_date d
ON f.order_date = d.date
GROUP BY d.year, d.quarter
ORDER BY d.year, d.quarter;

-- Q7: Gender-wise Sales
SELECT
    gender,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_sales), 2) AS total_sales
FROM fact_orders
GROUP BY gender
ORDER BY total_sales DESC;

-- Q8: Customer-wise Sales
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(total_sales), 2) AS total_spending
FROM fact_orders
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 10;

-- Q9: Weekend vs Weekday Sales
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

-- Q10: Age Group-wise Sales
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