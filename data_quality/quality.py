from transformations.spark import get_spark
from pathlib import Path


def run_quality_checks(config):
    spark = get_spark()

    silver = Path(config["data"]["processed_path"]) / "silver"

    df = spark.read.format("delta").load(str(silver / "fact_applications"))

    # duplicate check
    dup = df.groupBy("application_id").count().filter("count > 1")
    if dup.count() > 0:
        raise Exception("Duplicate IDs found")

    # anomaly detection
    anomalies = df.filter("apply_date IS NOT NULL AND event_timestamp < apply_date")
    anomalies.write.format("delta").mode("overwrite").save(str(silver / "anomalies"))