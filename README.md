# Data Engineer Take Home - GL_Assignment_Rupesh_Kumar

## Overview
This project implements a production-grade CDC pipeline using Delta Lake and MERGE (upsert).

## Architecture
Bronze (Delta raw) -> Silver (Delta curated) -> Analytics (DuckDB)

## Key Features
- Delta Lake storage
- CDC pipeline using MERGE (upsert)
- Idempotent pipeline
- Data quality checks
- Anomaly detection

## Tech Stack
- PySpark
- Delta Lake
- DuckDB

## Run Instructions
pip install -r requirements.txt
python run_pipeline.py

## Design Decisions
- Delta Lake chosen for ACID transactions and MERGE support
- MERGE used for CDC (incremental updates)
- Pathlib used for cross-platform compatibility

## CDC Strategy
- Match on application_id
- Update existing records
- Insert new records

## Data Quality
- Duplicate detection
- Anomaly detection (event before apply)

## Scaling (10TB scenario)
- Use partitioning (by date/job_id)
- Store in S3/ADLS
- Use Spark cluster
- Enable Z-ordering

## AI Usage
Used AI for structuring and boilerplate code
