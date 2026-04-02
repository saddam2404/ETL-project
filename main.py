from extract import extract_data
from transform import transform_data
from load import load_data

def run_etl():
    raw_data = extract_data()
    cleaned_data = transform_data(raw_data)
    load_data(cleaned_data)
    print("ETL pipeline completed successfully")

if __name__ == "__main__":
    run_etl()