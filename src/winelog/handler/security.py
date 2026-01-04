import json

from winelog.utils import logger
from winelog.config import RECORD_FIELDS

def parse_json(json_string, max_size = 1024*1024):    
    if len(json_string) > max_size:
        logger.error(f"Message too large (max {max_size} bytes)")
        raise ValueError(f"Message too large (max {max_size} bytes)")
    
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as e:
        logger.error(f"Invaild JSON: {e}")
        
    if not isinstance(data, dict):
        logger.error(f"JSON must be an object")
    
    for i, record in enumerate(data):
        if record.lower() not in RECORD_FIELDS:
            logger.warning(f"{record} not in acceptable fields. Removing {record}")
            data.pop(record)
            
    return data