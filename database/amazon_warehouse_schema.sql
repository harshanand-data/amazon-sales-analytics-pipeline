-- 1. Create Customers Dimension Table
CREATE TABLE dim_customers (
    customer_id VARCHAR(100) PRIMARY KEY,
    customer_name VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100)
);

-- 2. Create Products Dimension Table
CREATE TABLE dim_products (
    product_id VARCHAR(100) PRIMARY KEY,
    product_name TEXT,
    category VARCHAR(150),
    brand VARCHAR(150),
    unit_price NUMERIC(12, 2)
);

-- 3. Create Central Sales Fact Table
CREATE TABLE fact_sales (
    order_id VARCHAR(100) PRIMARY KEY,
    order_date TIMESTAMP,
    customer_id VARCHAR(100) REFERENCES dim_customers(customer_id),
    product_id VARCHAR(100) REFERENCES dim_products(product_id),
    seller_id VARCHAR(100),
    quantity INT,
    discount NUMERIC(10, 2),
    tax NUMERIC(10, 2),
    shipping_cost NUMERIC(10, 2),
    total_amount NUMERIC(14, 2),
    payment_method VARCHAR(50),
    order_status VARCHAR(50)
);