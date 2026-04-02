import sqlite3
import os

def load_data(dataframes):
    db_path = os.path.join("output", "utility_data.db")
    conn = sqlite3.connect(db_path)

    for table_name, df in dataframes.items():
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"Loaded table '{table_name}' into SQLite database")

    conn.close()
    print(f"Database saved at: {db_path}")