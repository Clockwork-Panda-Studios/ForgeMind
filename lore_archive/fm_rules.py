import json

def fm_load_rules(path="fm_rules.json"):
    with open(path, "r") as f:
        return json.load(f)