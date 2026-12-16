import json, os
def target():
    if not os.path.exists("relocation.json"):
        raise RuntimeError("missing relocation.json")
    return json.load(open("relocation.json"))["settlement_to"]
