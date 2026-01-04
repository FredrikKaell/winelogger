import json
from winelog.config import DATA_DIR

def save_to_file(data):
    json_str = json.dumps(data, indent=4)
    with open(DATA_DIR / "reviews.json", "w") as f:
        f.write(json_str)
