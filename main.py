
import json

import requests

r = requests.get("https://rickandmortyapi.com/api/character", params={"status": "alive", "page":2 }, timeout=30)
# for this POC -> I want to resetict myself to only using the REST API i have plans to do it via graphl for another project. so smaller scope.
# also I want to REALLY learn REST before moving on to GraphQL so i can appreciate the differences and use cases

r.raise_for_status()

data = r.json

print(data)

print(r)

print(json.dumps(data, indent=2))

