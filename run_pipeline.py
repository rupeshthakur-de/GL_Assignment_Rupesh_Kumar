import yaml
import logging
from ingestion.ingest import run_ingestion
from transformations.transform import run_transformations
from data_quality.quality import run_quality_checks
from analytics.metrics import run_metrics

logging.basicConfig(level=logging.INFO)


def load_config():
    with open("config/config.yaml") as f:
        return yaml.safe_load(f)


def main():
    config = load_config()

    logging.info("Starting ingestion...")
    run_ingestion(config)

    logging.info("Running transformations (CDC MERGE)...")
    run_transformations(config)

    logging.info("Running data quality checks...")
    run_quality_checks(config)

    logging.info("Running analytics...")
    run_metrics(config)

    logging.info("Pipeline completed successfully")


if __name__ == "__main__":
    main()