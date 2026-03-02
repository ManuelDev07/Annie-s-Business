import os
import sys
import pandas as pd
import re

# Add the root directory to the path to import the app.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from sqlalchemy.exc import SQLAlchemyError

app = create_app()

# Mapping the CSV files to the respective table in the database
CSV_TABLE_MAPPING = {
    '2017PurchasePricesDec.csv': 'purchase_price',
    'BegInvFINAL12312016.csv': 'beginning_inventory',
    'EndInvFINAL12312016.csv': 'ending_inventory',
    'InvoicePurchases12312016.csv': 'invoice_purchase',
    'PurchasesFINAL12312016.csv': 'purchase',
    'SalesFINAL12312016.csv': 'sale'
}

def camel_to_snake(name: str) -> str:
    """Convert a CamelCase name to snake_case"""

    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)

    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

def clean_columns(df: pd.DataFrame, table_name: str) -> pd.DataFrame:
    """Clean and adjust the column names to match app/models.py"""

    df.columns = [camel_to_snake(col).strip() for col in df.columns]

    # Rename "vendor_no" to "vendor_number" to match model field
    if 'vendor_no' in df.columns:
        df.rename(columns={'vendor_no': 'vendor_number'}, inplace=True)

    return df

def generate_test_data() -> None:
    docs_dir = os.path.join(app.root_path, 'docs')
    
    with app.app_context():
        connection = db.engine # Connection to the database
        
        # Reading every file and inserting it into database
        for filename, tablename in CSV_TABLE_MAPPING.items():
            filepath = os.path.join(docs_dir, filename)
            
            # Next file if dont exist
            if not os.path.exists(filepath):
                print(f'*** Archivo no encontrado: {filepath} ***')
                continue
                
            print(f'*** Generando la data de prueba de {filename} hacia la tabla {tablename} ***')
            
            # Use pandas in chunks to avoid RAM overflow
            chunk_size = 50000
            chunk_count = 0
            
            # Reading every row and registering it into database
            try:
                for chunk in pd.read_csv(filepath, chunksize=chunk_size, low_memory=False):
                    chunk_count += 1
                    
                    # Clean and adjust column names
                    chunk = clean_columns(chunk, tablename)
                    
                    # Insert chunk read it into database
                    chunk.to_sql(name=tablename, con=connection, if_exists='append', index=False)
                    # print(f'*** Bloque {chunk_count} evaluado: {(chunk_count * chunk_size):,} filas registradas. ***')
                    
                print(f'*** Registro finalizado exitosamente para {filename}. Total bloques: {chunk_count} ***')
            except Exception as e:
                print(f'*** ERROR: Falló el registro de {filename}: {e} ***')


if __name__ == '__main__':
    print('INICIANDO REGISTRO DE DATOS A BASE DE DATO')
    generate_test_data()
    print('FINALIZADO!!!')
