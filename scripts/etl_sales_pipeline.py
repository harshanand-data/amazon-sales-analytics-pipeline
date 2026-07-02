import os
import pandas as pd

def run_sales_etl():
    print("🚀 Initializing Amazon E-Commerce ETL Pipeline...")
    
    # 1. Define exact relative project file structures
    # Using the exact casing of your file name to match your local path
    raw_data_path = os.path.join("data", "Amazon_raw_data.csv")
    clean_dir = os.path.join("data", "processed")
    os.makedirs(clean_dir, exist_ok=True)
    
    # Check if raw data exists
    if not os.path.exists(raw_data_path):
        print(f"❌ Error: Cannot find raw file at {raw_data_path}. Please check folder placement.")
        return
        
    # 2. Extract: Read raw data sheet
    print("📖 Extracting raw dataset records...")
    df = pd.read_csv(raw_data_path)
    
    # 3. Transform: Clean and Format Types
    print("🧹 Cleaning missing indices and parsing transaction constraints...")
    
    # Handle missing essential IDs safely
    df = df.dropna(subset=['OrderID', 'CustomerID', 'ProductID'])
    
    # Standardize transaction times
    df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
    
    # Clean numerical figures to ensure positive values
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').fillna(1).clip(lower=1)
    df['UnitPrice'] = pd.to_numeric(df['UnitPrice'], errors='coerce').fillna(0.0)
    df['TotalAmount'] = pd.to_numeric(df['TotalAmount'], errors='coerce').fillna(0.0)
    
    # 4. Model Generation: Isolate Dimensions & Facts
    print("🏗️ Modeling Star Schema dimensions...")
    
    # --- DIM CUSTOMERS ---
    dim_customers = df[['CustomerID', 'CustomerName', 'City', 'State', 'Country']].drop_duplicates(subset=['CustomerID'])
    dim_customers.columns = ['customer_id', 'customer_name', 'city', 'state', 'country']
    
    # --- DIM PRODUCTS ---
    dim_products = df[['ProductID', 'ProductName', 'Category', 'Brand', 'UnitPrice']].drop_duplicates(subset=['ProductID'])
    dim_products.columns = ['product_id', 'product_name', 'category', 'brand', 'unit_price']
    
    # --- FACT SALES ---
    fact_sales = df[[
        'OrderID', 'OrderDate', 'CustomerID', 'ProductID', 'SellerID',
        'Quantity', 'Discount', 'Tax', 'ShippingCost', 'TotalAmount', 
        'PaymentMethod', 'OrderStatus'
    ]]
    fact_sales.columns = [
        'order_id', 'order_date', 'customer_id', 'product_id', 'seller_id',
        'quantity', 'discount', 'tax', 'shipping_cost', 'total_amount',
        'payment_method', 'order_status'
    ]
    
    # 5. Load: Save structured datasets out cleanly
    print("💾 Storing clean dimension and fact sheets back to disk...")
    dim_customers.to_csv(os.path.join(clean_dir, "dim_customers.csv"), index=False)
    dim_products.to_csv(os.path.join(clean_dir, "dim_products.csv"), index=False)
    fact_sales.to_csv(os.path.join(clean_dir, "fact_sales.csv"), index=False)
    
    print("🎉 ETL pipeline successfully processed files and split schemas!")

if __name__ == "__main__":
    run_sales_etl()