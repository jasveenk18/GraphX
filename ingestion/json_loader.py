import json

def load_json(file):
    data = json.load(file)
    return str(data)