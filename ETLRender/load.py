import pandas as pd
from app.database import engine

def load_presentation():
    print("--- ETL: Loading to Presentation (The BIG TABLE) ---")
    
    try:
        print("Fetching cleaned data from Render...")
        df_j = pd.read_sql('transformed_japan', engine)
        df_m = pd.read_sql('transformed_myanmar', engine)

        print("Consolidating Japan and Myanmar data into one table...")
        big_table = pd.concat([df_j, df_m], ignore_index=True)
        big_table = big_table.drop_duplicates()

        # Formatting for Analytics queries
        big_table.columns = [col.replace('-', '_').title() for col in big_table.columns]
        big_table = big_table.rename(columns={
            'Invoice_Id': 'Invoice_ID', 'Branch_Id': 'Branch_ID',
            'Customer_Id': 'Customer_ID', 'Product_Id': 'Product_ID',
            'Total_Usd': 'Total_in_USD'
        })

        print("Uploading THE BIG TABLE to Render...")
        big_table.to_sql('presentation_final_sales', engine, if_exists='replace', index=False)

        print("-" * 30)
        print("✅ ETL PROCESS COMPLETE!")
        print(f"Total Rows: {len(big_table)}")
        print("-" * 30)

    except Exception as e:
        print(f"❌ Error during Load: {e}")

if __name__ == "__main__":
    load_presentation()