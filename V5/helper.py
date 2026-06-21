import json

def load_schema(path="json_schema.json"):
    with open(path, "r") as f:
        return json.load(f)