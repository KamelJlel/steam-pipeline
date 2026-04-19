import os
import sys
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ingestion.fetch_steam import fetch_top_games, save_to_db


def run_pipeline():
    data = fetch_top_games()
    save_to_db(data)


def export_to_sqlite():
    import duckdb
    import sqlite3

    with duckdb.connect('/opt/airflow/data/steam.duckdb') as duck_conn, \
            sqlite3.connect('/opt/airflow/data/steam_viz.db') as sqlite_conn:
        tables = [
            'top_games',
            'free_vs_paid',
            'most_improved',
            'controversy_index',
            'rating_vs_players',
        ]

        for table in tables:
            df = duck_conn.execute(f'select * from {table}').fetchdf()
            df.to_sql(table, sqlite_conn, if_exists='replace', index=False)

    print('Exported to SQLite!')

with DAG(
    'steam_pipeline',
    start_date=datetime(2026, 1, 1),
    schedule_interval='@hourly',
    catchup=False
) as dag:

    fetch_task = PythonOperator(
        task_id='fetch_and_save',
        python_callable=run_pipeline
    )

    dbt_task = BashOperator(
        task_id='run_dbt',
        bash_command='cd /opt/airflow/dbt_project && dbt run --profiles-dir /opt/airflow/dbt_project',
    )

    export_task = PythonOperator(
        task_id='export_to_sqlite',
        python_callable=export_to_sqlite
    )

    fetch_task >> dbt_task >> export_task