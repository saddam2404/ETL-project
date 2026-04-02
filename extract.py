import pandas as pd
import os

def extract_data():
    data_folder = "data"
    dataframes = {}

    for file_name in os.listdir(data_folder):
        if file_name.endswith(".csv"):
            file_path = os.path.join(data_folder, file_name)
            table_name = file_name.replace(".csv", "")
            df = pd.read_csv(file_path)
            dataframes[table_name] = df
            print(f"Loaded {file_name} with {len(df)} rows")

    return dataframes