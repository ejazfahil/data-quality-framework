# Runbook v2 2024-09-16

## Referential integrity failure
- Find orphan FK keys in the report
- Trace upstream join or load DAG

## Duplicate row failure
- Check if dedup step ran in Airflow
- Verify source system for duplicates

## Schema failure
- Check upstream for renamed/dropped columns
