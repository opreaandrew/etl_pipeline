from extract import extract_data
from transform import transform_data
from load import load_data

def run_etl():
    try:
        raw = extract_data("https://randomuser.me/api/?results=5")
        if raw is None:
            print("Extraction failed. Aborting ETL.")
            return
        cleaned = transform_data(raw)
        load_data(cleaned)
    except Exception as e:
        print(f"ETL process failed: {e}")

if __name__ == "__main__":
    run_etl()