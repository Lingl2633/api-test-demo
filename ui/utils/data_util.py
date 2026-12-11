import os

import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_yaml(filename: str):

    path = os.path.join(BASE_DIR, "data", filename)
    with open(path, encoding="UTF-8") as f:
        return yaml.safe_load(f)