import pandas as pd
import sqlite3

class ETLPipeline:
    def __init__(self, db_path='data.db'):
        self.db_path = db_path

    def extract(self, file_path):
        return pd.read_csv(file_path)

    def transform(self, df):
        df['transformed_col'] = df['col'] * 2  # Example transformation
        return df

    def load(self, df, table_name):
        with sqlite3.connect(self.db_path) as conn:
            df.to_sql(table_name, conn, if_exists='replace', index=False)

# Demo
if __name__ == "__main__":
    etl = ETLPipeline()
    df = etl.extract('sample_data.csv')  # Assume file exists
    transformed = etl.transform(df)
    etl.load(transformed, 'processed_data')
    print("ETL completed.")
