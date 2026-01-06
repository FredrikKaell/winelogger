import json

from winelog.config import DATA_DIR
from winelog.utils import logger

def save_to_file(data, author):
    logger.info(f"New line added to file")
    with open(DATA_DIR / "reviews.json", "r+", encoding='utf8') as f:
        file_data = json.load(f)
        
        author_exist = file_data.get(author, None)
        
        if not author_exist:
            file_data[author] = []

        try:
            file_data[author].append(data)
        except Exception as e:
            logger.error(f"Error when appending data: {e}")

        f.seek(0)
        json.dump(file_data, f, indent=4)



if __name__ == "__main__":
    data = { "type" : "Chinon",
            "country" : "Frankrike",
            "region" : "Chinon"
            }
    save_to_file(data, "TEST")