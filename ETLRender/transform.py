import pandas as pd
from app.database import engine

def run_transformations():
    def get_df(table, name_label):
        df = pd.read_sql(f"SELECT * FROM {table}", engine)
        df.columns = [c.replace("'", "").replace('"', "").strip().lower() for c in df.columns]
        # Rename the 'name' column immediately to avoid the 'name_x' error
        if 'name' in df.columns:
            df = df.rename(columns={'name': name_label})
        return df

    for country in ['japan', 'myanmar']:
        print(f"--- Processing {country.upper()} ---")
        try:
            # 1. Fetch tables with specific name labels
            sales = pd.read_sql(f"SELECT * FROM staging_{country}_sales", engine)
            sales.columns = [c.replace("'", "").replace('"', "").strip().lower() for c in sales.columns]
            
            items = get_df(f"staging_{country}_items", 'product_name')
            branch = get_df(f"staging_{country}_branch", 'branch_name')
            cust = get_df(f"staging_{country}_customers", 'customer_type') # or 'customer_name'
            pay = get_df(f"staging_{country}_payment", 'payment_method')

            # 2. Merge Logic (Now using unique names, no more suffix conflicts!)
            df = pd.merge(sales, items, left_on='product_id', right_on='id', how='left').drop(columns=['id'])
            df = pd.merge(df, branch, left_on='branch_id', right_on='id', how='left').drop(columns=['id'])
            df = pd.merge(df, cust, left_on='customer_id', right_on='id', how='left').drop(columns=['id'])
            df = pd.merge(df, pay, left_on='payment', right_on='id', how='left').drop(columns=['id'])

            # 3. Calculations
            rate = 0.0065 if country == 'japan' else 1.0
            if 'price' in df.columns and 'quantity' in df.columns:
                df['total_usd'] = (df['price'] * df['quantity'] * rate).round(2)
            
            df['store_location'] = country.title()
            
            # 4. Save intermediate table
            df.to_sql(f'transformed_{country}', engine, if_exists='replace', index=False)
            print(f"✅ Created transformed_{country} successfully.")
            
        except Exception as e:
            print(f"❌ Error transforming {country}: {e}")

if __name__ == "__main__":
    run_transformations()