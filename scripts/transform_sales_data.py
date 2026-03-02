import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from sqlalchemy import text

app = create_app()

def transform_data() -> None:
    """
        Execute ELT (Extract, Load, Transform).
        Takes raw data from the 'sale' and 'purchase_price' tables,
        calculates profitability massively using SQLite,
        and condenses the result in 'product_profitability' table.
    """
    with app.app_context():
        db.create_all()

        print('INICIANDO TRANSFORMACION DE DATOS...')

        with db.engine.connect() as connection:
            # Empty the table if admin run the script multiple times
            connection.execute(text("DELETE FROM product_profitability;"))
            
            # Generate the massive SQL query
            sql_transformation = text("""
                INSERT INTO product_profitability (
                    product_name, brand_name, total_revenue, total_cost, profitability, margin
                )
                SELECT 
                    s.description AS product_name, 
                    s.brand AS brand_name, 
                    SUM(s.sales_dollars) AS total_revenue,
                    SUM(s.sales_quantity * p.purchase_price) AS total_cost,
                    SUM(s.sales_dollars) - SUM(s.sales_quantity * p.purchase_price) AS profitability,
                    CASE 
                        WHEN SUM(s.sales_dollars) > 0 
                        THEN ((SUM(s.sales_dollars) - SUM(s.sales_quantity * p.purchase_price)) / SUM(s.sales_dollars)) * 100 
                        ELSE 0 
                    END AS margin
                FROM sale s
                JOIN purchase_price p ON s.description = p.description
                GROUP BY s.description, s.brand;
            """)
            
            # Execute the SQL query
            connection.execute(sql_transformation)
            connection.commit()

        # Finish
        print('FINALIZADO!!!')

if __name__ == '__main__':
    transform_data()
