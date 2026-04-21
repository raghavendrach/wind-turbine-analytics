import pymysql
import random
import time
from datetime import datetime

MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'Raghurg@008'
MYSQL_DB = 'windturbine_db'

conn = pymysql.connect(host=MYSQL_HOST, user=MYSQL_USER, password=MYSQL_PASSWORD)
cursor = conn.cursor()
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB};")
cursor.close()
conn.close()

conn = pymysql.connect(host=MYSQL_HOST, user=MYSQL_USER, password=MYSQL_PASSWORD, db=MYSQL_DB)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS wind_turbine_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Wind_speed FLOAT,
    Power FLOAT,
    Generator_speed FLOAT,
    Temperature FLOAT,
    Failure_status INT,
    Timestamp DATETIME
);
""")

def generate_data():
    wind_speed = round(random.uniform(2, 25), 2)
    power = wind_speed ** 3 + random.uniform(-50, 50)
    temp = random.uniform(20, 100)
    failure = 1 if temp > 80 else 0

    return (wind_speed, power, random.uniform(40,60), temp, failure, datetime.now())

try:
    for _ in range(1000):
        data = generate_data()
        cursor.execute("""
            INSERT INTO wind_turbine_data (Wind_speed, Power, Generator_speed, Temperature, Failure_status, Timestamp)
            VALUES (%s, %s, %s, %s, %s, %s);
        """, data)
    conn.commit()

    print("Data generation completed successfully.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    cursor.close()
    conn.close()