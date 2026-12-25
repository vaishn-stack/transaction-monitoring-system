import pandas as pd
import json
import logging

logging.basicConfig(level=logging.INFO)

def load_json(file_path):

    try:

        with open(file_path, "r", encoding="utf-8") as file:

            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("JSON must contain a list of records")

        df = pd.DataFrame(data)

        logging.info("JSON file loaded successfully")

        return df

    except FileNotFoundError:

        logging.error("JSON file not found")

        return None

    except json.JSONDecodeError:

        logging.error("Invalid JSON format")

        return None

    except Exception as e:

        logging.error(f"JSON loading error: {e}")

        return None