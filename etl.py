# etl.py
import pandas as pd
import mysql.connector
from config import DB_CONFIG

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    def load_csv_to_table(file_path, table_name):
        try:
            df = pd.read_csv(file_path)
        except FileNotFoundError:
            print(f"❌ File not found: {file_path}")
            return
        except Exception as e:
            print(f"❌ Failed to read {file_path}: {e}")
            return

        for _, row in df.iterrows():
            placeholders = ','.join(['%s'] * len(row))
            query = f"INSERT INTO {table_name} VALUES ({placeholders})"
            try:
                cursor.execute(query, tuple(row))
            except Exception as e:
                print(f"❌ Failed to insert into {table_name}: {e}")
        conn.commit()

    load_csv_to_table('data/patients.csv', 'patients')
    load_csv_to_table('data/doctors.csv', 'doctors')
    load_csv_to_table('data/drugs.csv', 'drugs')
    load_csv_to_table('data/prescriptions.csv', 'prescriptions')

except mysql.connector.Error as err:
    print(f"❌ Database error: {err}")
except Exception as e:
    print(f"❌ Unexpected error: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
