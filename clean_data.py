# clean_data.py
import pandas as pd

def clean_date(df):
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['order_date'] = df['order_date'].dt.strftime('%Y-%m-%d')
    return df

def clean_city(df):
    city_map = {'kolkata':'Kolkata','kolkatta':'Kolkata','bombay':'Mumbai','new delhi':'Delhi','madras':'Chennai'}
    df['city'] = df['city'].astype(str).str.strip().str.lower()
    df['city'] = df['city'].replace(city_map)
    df['city'] = df['city'].str.title()
    return df

def clean_price(df):
    df['price'] = df['price'].astype(str).str.replace('₹','',regex=False).str.replace(',','',regex=False).str.strip()
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    return df

def clean_quantity(df):
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    df['quantity'] = df['quantity'].fillna(1).astype(int)
    return df

def clean_status(df):
    df['status'] = df['status'].astype(str).str.strip().str.lower()
    df['status'] = df['status'].replace({'done':'delivered','complete':'delivered','completed':'delivered'})
    df['status'] = df['status'].str.title()
    return df

def main():
    df = pd.read_csv('messy-orders-sample.csv')
    rows_before = len(df)
    print(f"Rows before: {rows_before}")
    df = clean_date(df)
    df = clean_city(df)
    df = clean_price(df)
    df = clean_quantity(df)
    df = clean_status(df)
    duplicates_removed = df.duplicated().sum()
    df = df.drop_duplicates()
    df = df.dropna(subset=['order_date','price'])
    df['total'] = df['price'] * df['quantity']
    df.to_csv('orders_clean.csv', index=False)
    print(f"Rows after: {len(df)}")
    print(f"Duplicates removed: {duplicates_removed}")
    print("What changed: Dates to YYYY-MM-DD, City fixed, Price cleaned, Blank Quantity=1, Status standardized")
    print("\nRevenue by City (Delivered):")
    print(df[df['status']=='Delivered'].groupby('city')['total'].sum())

if __name__ == "__main__":
    main()
