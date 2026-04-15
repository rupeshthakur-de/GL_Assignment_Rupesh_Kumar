import duckdb
from pathlib import Path


def run_metrics(config):
    silver = Path(config["data"]["processed_path"]) / "silver"

    con = duckdb.connect()

    result = con.execute(f"""
        SELECT job_id, COUNT(*)
        FROM '{silver}/fact_applications/*.parquet'
        GROUP BY job_id
    """).fetchall()

    print("Metrics:", result)