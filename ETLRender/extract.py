import pandas as pd
import os
from app.database import engine

def extract_to_staging():
    stores = {
        "japan": {"path": "data/japan_store/", "files": ["japan_branch", "japan_Customers", "japan_items", "japan_payment", "sales_data"]},
        "myanmar": {"path": "data/myanmar_store/", "files": ["myanmar_branch", "myanmar_customers", "myanmar_items", "myanmar_payment", "sales_data"]}
    }

    for store, info in stores.items():
        for file in info["files"]:
            file_path = f"{info['path']}{file}.csv"
            if os.path.exists(file_path):
                df = pd.read_csv(file_path)
                # Cleanup column names immediately
                df.columns = [c.lower().strip().replace(" ", "_") for c in df.columns]
                
                table_name = f"staging_{store}_{file.lower()}"
                if "sales_data" in file: table_name = f"staging_{store}_sales"
                
                df.to_sql(table_name, engine, if_exists="replace", index=False)
                print(f"✅ {table_name} uploaded. Columns: {list(df.columns)}")
            else:
                print(f"❌ File not found: {file_path}")

if __name__ == "__main__":
    extract_to_staging()