import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)

def load_csv(file_path):

    try:

        df = pd.read_csv(file_path)

        logging.info("CSV file loaded successfully")

        return df

    except FileNotFoundError:

        logging.error("CSV file not found")

        return None

    except pd.errors.EmptyDataError:

        logging.error("CSV file is empty")

        return None

    except Exception as e:

        logging.error(f"CSV loading error: {e}")

        return None