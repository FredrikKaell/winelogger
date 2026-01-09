import json
from pathlib import Path

from winelog.config import DATA_DIR
from winelog.utils import logger

def save_to_file(data, author):
    
    if not Path(DATA_DIR / "reviews.json").exists():
        try:
            with open(DATA_DIR / "reviews.json", 'x') as file:
                file.write()
        except Exception as e:
            logger.error(f"Error : {e}")
    

    with open(DATA_DIR / "reviews.json", "r+", encoding='utf8') as f:
        file_data = {}
        try:
            file_data = json.load(f)
            author_exist = file_data.get(author, None)
            if not author_exist:
                file_data[author] = []
        except:
            logger.warning(f"File empty.")
 
        if not file_data:
            file_data[author] = [data]
        else:
            file_data[author].append(data)           

        f.seek(0)
        json.dump(file_data, f, indent=4)

    logger.info(f"New line added to file")

if __name__ == "__main__":
    data = { "type" : "Chinon",
            "country" : "Frankrike",
            "region" : "Chinon"
            }
    save_to_file(data, "TEST")
    