FROM apache/airflow:2.6.3
USER root
RUN apt-get update && apt-get install -y gcc python3-dev
USER airflow
RUN pip install duckdb pandas dbt-duckdb