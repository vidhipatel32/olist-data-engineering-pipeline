"""Orchestrate the Olist ingestion and dbt transformation pipeline."""

from datetime import timedelta

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG
from pendulum import datetime


PROJECT_DIR = "/opt/airflow/project"
DBT_PROFILES_DIR = "/opt/airflow/dbt"


with DAG(
    dag_id="olist_ecommerce_pipeline",
    description="Load Olist CSV files, build dbt models, and run data tests.",
    schedule=None,
    start_date=datetime(2026, 1, 1, tz="Australia/Sydney"),
    catchup=False,
    default_args={
        "owner": "vidhi",
        "retries": 1,
        "retry_delay": timedelta(minutes=2),
    },
    tags=["olist", "data-engineering", "dbt"],
) as dag:

    inspect_raw_data = BashOperator(
        task_id="inspect_raw_data",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            "python scripts/inspect_raw_data.py"
        ),
    )

    load_raw_to_postgres = BashOperator(
        task_id="load_raw_to_postgres",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            "python scripts/load_raw_to_postgres.py"
        ),
    )

    run_dbt_models = BashOperator(
        task_id="run_dbt_models",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"dbt run --project-dir {PROJECT_DIR} "
            f"--profiles-dir {DBT_PROFILES_DIR}"
        ),
    )

    test_dbt_models = BashOperator(
        task_id="test_dbt_models",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"dbt test --project-dir {PROJECT_DIR} "
            f"--profiles-dir {DBT_PROFILES_DIR}"
        ),
    )
    validate_pipeline = BashOperator(
        task_id="validate_pipeline",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            "python scripts/validate_pipeline.py"
        ),
    )

    (
    inspect_raw_data
    >> load_raw_to_postgres
    >> run_dbt_models
    >> test_dbt_models
    >> validate_pipeline
)