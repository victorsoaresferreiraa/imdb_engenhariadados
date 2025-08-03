from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import imdb_pipeline  # seu script acima, assumindo que está no mesmo diretório ou no PYTHONPATH

default_args = {
    'owner': 'victor',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'imdb_data_pipeline',
    default_args=default_args,
    description='Pipeline simples para coletar e processar dados do IMDB',
    schedule_interval='@daily',  # roda todo dia
    start_date=datetime(2025, 8, 1),
    catchup=False,
) as dag:

    task_scrape = PythonOperator(
        task_id='scrape_imdb',
        python_callable=imdb_pipeline.scrape_imdb,
    )

    task_process = PythonOperator(
        task_id='process_data',
        python_callable=imdb_pipeline.process_data,
        op_args=['/opt/airflow/data/imdb_raw.json'],
    )

    task_save = PythonOperator(
        task_id='save_to_storage',
        python_callable=imdb_pipeline.save_to_db_or_storage,
        op_args=['/opt/airflow/data/imdb_filtered.json'],
    )

    # Ordem de execução
    task_scrape >> task_process >> task_save
