import pandas as pd

def clean_dataframe(df):
    df = df.drop_duplicates()

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    return df

def transform_data(dataframes):
    cleaned_data = {}

    for table_name, df in dataframes.items():
        cleaned_df = clean_dataframe(df)
        cleaned_data[table_name] = cleaned_df
        print(f"Cleaned table: {table_name}")

    return cleaned_data