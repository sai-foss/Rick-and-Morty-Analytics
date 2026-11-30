# Rick and Morty ETL Pipeline

Pulls characters, locations and episodes from the [Rick and Morty API](https://rickandmortyapi.com/) with [dlt](https://dlthub.com/), loads them into DuckDB, and visualizes them in [Apache Superset](https://superset.apache.org/), an open-source BI tool.

## Dashboard

**MVP:** [Rick and Morty dashboard](https://superset.sudosai.com/superset/dashboard/rick-and-morty/). More insights coming soon.

## Run

```bash
pip install -r requirements.txt
python main.py  # writes data/rick_and_morty.duckdb
```
