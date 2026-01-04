import json

from winelog.utils import logger
from winelog.config import RECORD_FIELDS

def parse_json(json_string, max_size = 1024*1024):    
    if len(json_string) > max_size:
        logger.error(f"Message too large (max {max_size} bytes)")
        raise ValueError(f"Message too large (max {max_size} bytes)")

    try:
        original_data = json.loads(json_string)
    except json.JSONDecodeError as e:
        logger.error(f"Invaild JSON: {e}")

    if not isinstance(original_data, dict):
        logger.error(f"JSON must be an object")

    data = {record: value for record, value in original_data.items() if record.lower() in RECORD_FIELDS}
    if len(data) < len(original_data):  # original_data är den ursprungliga dikten
        removed_items = set(original_data) - set(data)
        for item in removed_items:
            logger.warning(f"{item} not in acceptable fields. Removing {item}")

    print("="*30)
    print(data)        
    return data
