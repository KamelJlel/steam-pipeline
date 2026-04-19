# Steam Gaming Analytics Pipeline

An end-to-end data engineering pipeline that ingests real-time Steam gaming data, transforms it with dbt, and visualizes it in a Metabase dashboard.

## Architecture
Steam API → Python → DuckDB → Airflow → dbt → SQLite → Metabase

## Tech Stack

| Layer | Tool |
|-------|------|
| Ingestion | Python, requests |
| Storage | DuckDB |
| Orchestration | Apache Airflow |
| Transformation | dbt |
| Visualization | Metabase |
| Containerization | Docker |

## Dashboard

4 live charts updated hourly:
- **Top Games by Players** — top 10 most played games on Steam
- **Controversy Index** — high player count but high negative reviews
- **Free vs Paid** — average concurrent players by price type
- **Rating vs Players** — review score vs player count per game

## How It Works

1. Airflow triggers the pipeline every hour
2. Python fetches top 100 games from the SteamSpy API
3. Raw data is stored in DuckDB with timestamps
4. dbt runs 5 transformation models (staging + marts)
5. Transformed data is exported to SQLite
6. Metabase reads from SQLite and updates the dashboard

## Running Locally

```bash
git clone https://github.com/KamelJlel/steam-pipeline.git
cd steam-pipeline
docker compose up
```

Airflow UI: `http://localhost:8080` (admin/admin)  
Metabase: `http://localhost:3000`
