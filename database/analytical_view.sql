CREATE OR REPLACE VIEW vw_executive_sales_summary AS
SELECT 
    p.category AS product_category,
    p.brand AS product_brand,
    c.country AS customer_country,
    c.state AS customer_state,
    f.payment_method,
    f.order_status,
    DATE_TRUNC('month', f.order_date)::DATE AS sales_month,
    COUNT(f.order_id) AS total_orders,
    SUM(f.quantity) AS total_units_sold,
    SUM(f.total_amount) AS gross_revenue,
    SUM(f.discount) AS total_discounts_given,
    SUM(f.shipping_cost) AS total_shipping_revenue,
    AVG(f.total_amount) AS average_order_value
FROM fact_sales f
JOIN dim_products p ON f.product_id = p.product_id
JOIN dim_customers c ON f.customer_id = c.customer_id
GROUP BY 
    p.category, 
    p.brand, 
    c.country, 
    c.state, 
    f.payment_method, 
    f.order_status, 
    DATE_TRUNC('month', f.order_date);

CREATE OR REPLACE VIEW vw_customer_regional_behavior AS
SELECT 
    c.city,
    c.state,
    COUNT(DISTINCT c.customer_id) AS unique_customer_count,
    SUM(f.total_amount) AS regional_gross_sales,
    SUM(f.quantity) AS regional_units_purchased,
    ROUND(SUM(f.total_amount) / COUNT(DISTINCT f.order_id), 2) AS regional_aov
FROM fact_sales f
JOIN dim_customers c ON f.customer_id = c.customer_id
GROUP BY c.city, c.state;