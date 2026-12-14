from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, Param

@dag(dag_id="horeca_reporting", schedule="0 9 * * *",
     start_date=pendulum.datetime(2025, 1, 1, tz="UTC"), catchup=False,
     default_args={"retries": 2, "retry_delay": timedelta(minutes=2)},
     params={"min_amount": Param(0, type="number", minimum=0)},
     tags=["horeca", "reporting"])
def reporting():
    @task
    def read_branch(branch):
        import csv
        from pathlib import Path
        from airflow.sdk import get_current_context
        threshold = get_current_context()["params"]["min_amount"]
        with (Path("/opt/airflow/data") / f"{branch}.csv").open() as f:
            return [{"order_id": r["order_id"], "branch": branch,
                     "amount": float(r["amount"])} for r in csv.DictReader(f)
                    if float(r["amount"]) >= threshold]

    @task
    def aggregate(a, b):
        from pipeline_logic import summarize
        return summarize(a + b)

    @task
    def export(rows):
        import pandas as pd
        from pathlib import Path
        from airflow.sdk import get_current_context
        date = get_current_context()["logical_date"].strftime("%Y-%m-%d")
        path = Path("/opt/airflow/output") / f"report_{date}.xlsx"
        path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_excel(path, index=False)
        return str(path)

    export(aggregate(read_branch.override(task_id="read_north")("north"),
                     read_branch.override(task_id="read_south")("south")))

reporting()
