import pandas as pd
from app.data.db import connect_database

def get_all_datasets():
    #fetch all dataset metadata from the database and returns pd dataframe containing all the data.
    #establishes a connection to the SQLite database
    conn = connect_database()
    df = pd.read_sql_query("SELECT * FROM datasets_metadata", conn)
    #close the database connection
    conn.close()
    return df