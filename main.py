import requests

r = requests.get("https://rickandmortyapi.com/api/", timeout=30)


if (r.status_code != 200):
    print("API issue, status code ",r.status_code)


import dlt
import duckdb
from dlt.sources.rest_api import rest_api_source

source = rest_api_source({
    "client": {"base_url": "https://rickandmortyapi.com/api/"},
    "resources": [
        {
          "name": "character",
          "endpoint": {"path": "character/"},
        },
                {
          "name": "locations",
          "endpoint": {"path": "location/"},
        },
                {
          "name": "episodes",
          "endpoint": {"path": "episode/"},
        },
    ],
})

# Superset's DuckDB is 1.4.x (its Python 3.10 image can't run DuckDB 2.x), so new files must use the 1.4 format.
# The setting only applies when the file is created, so dlt must write through this connection.
with duckdb.connect(
    "data/rick_and_morty.duckdb",
    config={"storage_compatibility_version": "v1.4.0"},
) as con:
    pipeline = dlt.pipeline(
        pipeline_name="rick_and_morty_api",
        destination=dlt.destinations.duckdb(con),
        dataset_name="rick_and_morty_data",
    )
    pipeline.run(source)

### !!! next to do implement json dump hashing before dlt flattening to "check" if there is any new data, if yes just replace the DB file (with trashcan versioning) since the entirety of the api has so little data.


## add duckdb to superset 

