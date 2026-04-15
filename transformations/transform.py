from delta.tables import DeltaTable
from transformations.spark import get_spark
from pathlib import Path


def run_transformations(config):
    spark = get_spark()

    base = Path(config["data"]["processed_path"])
    bronze = base / "bronze"
    silver = base / "silver"

    apps_df = spark.read.format("delta").load(str(bronze / "applications"))

    target_path = str(silver / "fact_applications")

    if DeltaTable.isDeltaTable(spark, target_path):
        target = DeltaTable.forPath(spark, target_path)

        target.alias("t").merge(
            apps_df.alias("s"),
            "t.application_id = s.application_id"
        ).whenMatchedUpdateAll() \
         .whenNotMatchedInsertAll() \
         .execute()

    else:
        apps_df.write.format("delta").mode("overwrite").save(target_path)