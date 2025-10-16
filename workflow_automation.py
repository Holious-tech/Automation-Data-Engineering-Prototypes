from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from etl_pipeline import ETLPipeline

def run_etl():
    etl = ETLPipeline()
    df = etl.extract('data.csv')
    transformed = etl.transform(df)
    etl.load(transformed, 'daily_data')

dag = DAG(
    'data_workflow',
    default_args={'start_date': datetime(2023, 1, 1)},
    schedule_interval='@daily',
    catchup=False
)

task = PythonOperator(
    task_id='run_etl_task',
    python_callable=run_etl,
    dag=dag
)
