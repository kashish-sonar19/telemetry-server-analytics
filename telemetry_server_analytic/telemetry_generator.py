import mysql.connector
from faker import Faker
import random
import time
from datetime import datetime

# Faker library initializing 
fake = Faker('en_IN')


db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'telemetry_db'
}

def connect_to_db():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except mysql.connector.Error as err:
        print(f"Error connecting to MySQL: {err}")
        return None

def seed_dimensions(cursor, conn):
    print("Seeding Dimensions (Users and Endpoints)...")
    
    # 1. Seed Endpoints
    cursor.execute("SELECT COUNT(*) FROM Dim_Endpoints")
    if cursor.fetchone()[0] == 0:
        endpoints_data = [
            ('/api/login', 'POST'), ('/api/logout', 'POST'),
            ('/api/home_feed', 'GET'), ('/api/user/profile', 'GET'),
            ('/api/cart/add', 'POST'), ('/api/checkout/pay', 'POST'),
            ('/api/search', 'GET'), ('/api/settings', 'PUT')
        ]
        cursor.executemany("INSERT INTO Dim_Endpoints (api_route, http_method) VALUES (%s, %s)", endpoints_data)
        conn.commit()
        print("Inserted Endpoints.")

    # 2. Seed Users 
    cursor.execute("SELECT COUNT(*) FROM Dim_Users")
    if cursor.fetchone()[0] == 0:
        devices = ['Mobile', 'Desktop', 'Tablet']
        os_versions = ['iOS 16', 'Android 13', 'Windows 11', 'macOS 13', 'Ubuntu 22.04']
        
        users_data = []
        for _ in range(50):
            users_data.append((
                random.choice(devices),
                random.choice(os_versions),
                fake.city()
            ))
        cursor.executemany("INSERT INTO Dim_Users (device_type, os_version, location) VALUES (%s, %s, %s)", users_data)
        conn.commit()
        print("Inserted 50 Fake Users.")

def generate_live_traffic(cursor, conn):
    print("\n🚀 Starting Live Telemetry Traffic... (Press Ctrl+C to stop)")
    
    # Get max IDs to know the range
    cursor.execute("SELECT MAX(user_id) FROM Dim_Users")
    max_user_id = cursor.fetchone()[0]
    cursor.execute("SELECT MAX(endpoint_id) FROM Dim_Endpoints")
    max_endpoint_id = cursor.fetchone()[0]
    
    status_weights = [200]*80 + [404]*10 + [500]*5 + [401]*5 # 80% success, rest errors
    
    try:
        while True:
            # Generate fake log data
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            user_id = random.randint(1, max_user_id)
            endpoint_id = random.randint(1, max_endpoint_id)
            status_code = random.choice(status_weights)
            
            # Agar 500 error hai, toh response time zyada hoga (Lag)
            if status_code == 500:
                response_time = random.randint(2000, 5000) 
            else:
                response_time = random.randint(50, 800)

            # Insert into database
            sql = "INSERT INTO Fact_Logs (timestamp, user_id, endpoint_id, status_code, response_time_ms) VALUES (%s, %s, %s, %s, %s)"
            val = (timestamp, user_id, endpoint_id, status_code, response_time)
            cursor.execute(sql, val)
            conn.commit()

            
            print(f"[{timestamp}] User:{user_id:02d} | Endpoint:{endpoint_id:02d} | Status:{status_code} | Time:{response_time}ms")
            
            # Thoda delay taaki real traffic jaisa lage
            time.sleep(random.uniform(0.1, 1.0))
            
    except KeyboardInterrupt:
        print("\n🛑 Telemetry Generator Stopped by User.")

if __name__ == "__main__":
    db_connection = connect_to_db()
    if db_connection:
        db_cursor = db_connection.cursor()
        seed_dimensions(db_cursor, db_connection)
        generate_live_traffic(db_cursor, db_connection)
        
        db_cursor.close()
        db_connection.close()