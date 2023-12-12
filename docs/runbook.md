# Quality Runbook 2023-12-12

## Schema failure
- Check upstream pipeline for column renames
- Add migration to `schema/` dir

## SLA row-count failure
- Check Airflow DAG completed successfully
- Check source system availability

## Freshness failure
- Check `_loaded_at` column in raw table
- Re-trigger ingestion DAG
