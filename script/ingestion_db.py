import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db_in_chunks(file, engine, chunksize=500000):
    """Ingest CSV to DB in chunks"""
    table_name = file.replace('.csv', '')
    path = 'data/' + file

    print(f"\n📥 Loading in chunks: {file}")

    try:
        for chunk in pd.read_csv(path, chunksize=chunksize):
            print(f"Chunk shape: {chunk.shape}")
            chunk.to_sql(
                table_name,
                con=engine,
                if_exists='append',
                index=False
            )
        print(f"✔ Completed: {file}")

    except Exception as e:
        print(f"❌ Error for {file} → {e}")
        logging.error(f"Error for {file}: {e}")

def load_raw_data():
    """Load CSVs as DataFrame and ingest into DB"""
    start = time.time()

    for file in os.listdir('data'):
        if file.endswith('.csv'):
            logging.info(f'Ingesting {file} in db')
            ingest_db_in_chunks(file, engine)

    end = time.time()
    total_time = (end - start) / 60

    logging.info('---------Ingestion Completed-------------')
    logging.info(f'Total Time Taken {total_time} minutes')

if __name__ == '__main__':
    load_raw_data()
