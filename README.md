# Data Engineering Zoomcamp - Modulo 1

Entorno local con Docker Compose (PostgreSQL 17 + pgAdmin 4) e ingesta de `yellow_tripdata_2021-01.csv.gz` hacia la tabla `yellow_taxi_data`.

## Levantar el entorno
docker compose up -d

## Ejecutar la ingesta
source .venv/bin/activate
python ingest_data.py