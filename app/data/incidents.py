import pandas as pd
from app.data.db import connect_database

def insert_incident(date_reported, incident_type, severity, status, description, reported_by):
    #inserts a new cyber incident into the database.
    try:
        #connects to the database
        conn = connect_database()
        cursor = conn.cursor()

        #inserts incident into the cyber_incidents table
        cursor.execute('''
            INSERT INTO cyber_incidents 
            (date_reported, incident_type, severity, status, description, reported_by)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (date_reported, incident_type, severity, status, description, reported_by))

        #fetches the id of new added incident
        incident_id = cursor.lastrowid
        #commits the change and closes connection to database
        conn.commit()
        conn.close()
        return incident_id
    except Exception as e:
        print(f"Error inserting incident: {e}")
        return None

def get_all_incidents():
    #fetches all cyber incident records from the database.
    #connect to the database and execute SELECT query
    conn = connect_database()
    df = pd.read_sql_query("SELECT * FROM cyber_incidents", conn)
    conn.close()
    return df

def update_incident_status(incident_id, new_status):
    #updates the status of a specific cyber incident.
    conn = connect_database()
    cursor = conn.cursor()
    #execute update query
    cursor.execute(
        "UPDATE cyber_incidents SET status = ? WHERE id = ?",
        (new_status, incident_id)
    )
    conn.commit()
    conn.close()

def delete_incident(incident_id):
    #deletes a cyber incident from the database.
    conn = connect_database()
    cursor = conn.cursor()
    #executes the deletion query
    cursor.execute("DELETE FROM cyber_incidents WHERE id = ?", (incident_id,))
    conn.commit()
    conn.close()