from transformations.spark import get_spark
from pathlib import Path


def run_ingestion(config):
    spark = get_spark()

    raw = Path(config["data"]["raw_path"])
    bronze = Path(config["data"]["processed_path"]) / "bronze"

    spark.read.csv(str(raw / "jobs.csv"), header=True, inferSchema=True) \
        .dropDuplicates() \
        .write.format("delta").mode("overwrite").save(str(bronze / "jobs"))

    spark.read.json(str(raw / "candidates.json")) \
        .dropDuplicates() \
        .write.format("delta").mode("overwrite").save(str(bronze / "candidates"))

    spark.read.csv(str(raw / "applications.csv"), header=True, inferSchema=True) \
        .dropDuplicates() \
        .write.format("delta").mode("overwrite").save(str(bronze / "applications"))

    spark.read.json(str(raw / "workflow_events.jsonl")) \
        .dropDuplicates() \
        .write.format("delta").mode("overwrite").save(str(bronze / "workflow_events"))