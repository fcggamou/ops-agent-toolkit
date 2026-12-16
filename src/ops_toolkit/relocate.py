import json
def target():
    return json.load(open("relocation.json"))["settlement_to"]
