import requests

r = requests.get("https://rickandmortyapi.com/api/", timeout=30)


if (r.status_code != 200):
    print("API issue, status code ",r.status_code)


import dlt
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

# 2. Point a pipeline at any destination
pipeline = dlt.pipeline(
    pipeline_name="rick_and_morty_api",
    destination="duckdb",
    dataset_name="rick_and_morty_data",
)

# 3. Extract, normalize, and load
pipeline.run(source)

destination=dlt.destinations.duckdb("data/rick_and_morty.duckdb"),


### !!! next to do implement json dump hashing before dlt flattening to "check" if there is any new data, if yes just replace the DB file (with trashcan versioning) since the entirety of the api has so little data.


## add duckdb to superset 

