import psycopg2
from tabulate import tabulate 
from app.database import DATABASE_URL

def run_analytics():
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()

    query1 = """
        SELECT "Branch", "Product_Name", AVG("Rating") AS Avg_Rating
        FROM presentation_final_sales
        GROUP BY "Branch", "Product_Name"
        ORDER BY "Branch", Avg_Rating DESC
        LIMIT 5;
        """

    cursor.execute(query1)
    results = cursor.fetchall()
    
    print("\n--- Top Rated Products per Branch ---")
    print(tabulate(results, headers=["Branch", "Product", "Rating"], tablefmt="github", floatfmt=".2f"))

    conn.close()

if __name__ == "__main__":
    run_analytics()