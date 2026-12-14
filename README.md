# HoReCa Daily Reporting

Educational Apache Airflow 3.0 project for restaurant analytics.

## Pipeline
Two parallel CSV extraction tasks → validation and aggregation → Excel export.
Daily at 09:00 UTC; two retries; catchup disabled. Synthetic branch sales data.

## Run
```sh
docker compose up --build
```
Open http://localhost:8080, sign in with credentials from standalone logs, unpause the DAG and trigger it. Set the minimum order amount via DAG Params. Reports are available in the Docker output volume; copy one using docker compose cp airflow:/opt/airflow/output/. ./reports.

## Tests
```sh
python -m pip install pandas==2.2.3 pytest
python -m pytest -q
```
Inspect Graph and logs for failures. Fix invalid inputs and clear failed tasks. Runtime validation pending.
