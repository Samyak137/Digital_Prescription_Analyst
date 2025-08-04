import mysql.connector
import pandas as pd
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def fetch_all_prescriptions():
    conn = get_connection()
    query = """
        SELECT p.*, d.drug_name, d.standard_dose,
               pt.name AS patient_name, pt.age, pt.gender, pt.city AS patient_city,
               doc.name AS doctor_name, doc.specialization, doc.city AS doctor_city
        FROM prescriptions p
        JOIN drugs d ON p.drug_id = d.drug_id
        JOIN patients pt ON p.patient_id = pt.patient_id
        JOIN doctors doc ON p.doctor_id = doc.doctor_id
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def fetch_doctor_list():
    conn = get_connection()
    df = pd.read_sql("SELECT DISTINCT name FROM doctors", conn)
    conn.close()
    return df["name"].tolist()

def fetch_city_list():
    conn = get_connection()
    df = pd.read_sql("SELECT DISTINCT city FROM patients", conn)
    conn.close()
    return df["city"].tolist()
