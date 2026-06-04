import mysql.connector
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#  Database Configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',  
    'database': 'telemetry_db'
}

try:
    # connecting to MYSQL
    conn = mysql.connector.connect(**db_config)
    
    # SQL query for Joining the table
    query = """
    SELECT f.log_id, f.timestamp, f.status_code, f.response_time_ms,
           e.api_route, e.http_method, u.device_type, u.location
    FROM Fact_Logs f
    JOIN Dim_Endpoints e ON f.endpoint_id = e.endpoint_id
    JOIN Dim_Users u ON f.user_id = u.user_id
    """
    
    # converting sql queries into dataframe
    df = pd.read_sql(query, conn)
    conn.close()
    print(" Data successfully loaded into Pandas DataFrame!")

except Exception as e:
    print(f" Error: {e}")
    exit()

# --- DATA ANALYSIS SECTION ---

print("\n --- 1. DATAFRAME OVERVIEW ---")
print(df.head())  

# Pandas standard aggregation
print("\n --- 2. AVERAGE RESPONSE TIME BY API ROUTE (Pandas) ---")
avg_time = df.groupby('api_route')['response_time_ms'].mean().reset_index()
print(avg_time)

# NUMPY MAGIC: P95 Percentile Latency (Interviewers ka favorite topic!)
# Iska matlab 95% requests is time se tez thin, aur baki 5% requests mein slow lag aaya.
print("\n --- 3. P95 LATENCY BOTTLE-NECKS (NumPy) ---")
p95_time = df.groupby('api_route')['response_time_ms'].agg(lambda x: np.percentile(x, 95)).reset_index()
p95_time.columns = ['api_route', 'p95_response_ms']
print(p95_time)

# Error Filtering using Pandas
print("\n --- 4. TOTAL SERVER ERRORS (500) BY ENDPOINT ---")
server_errors = df[df['status_code'] == 500]
error_counts = server_errors.groupby('api_route').size().reset_index(name='total_crashes')
print(error_counts)


# --- DATA VISUALIZATION SECTION ---

# using matplotlib and seaborn for Quick graph plotting
print("\n Generating Insights Plot...")
plt.figure(figsize=(10, 5))
sns.set_theme(style="darkgrid")

# Response time bar chart
sns.barplot(x='response_time_ms', y='api_route', data=df, estimator=np.mean, errorbar=None, palette='coolwarm')

plt.title('Backend Server Health: Average API Latency (ms)', fontsize=14, fontweight='bold')
plt.xlabel('Average Response Time (ms)', fontsize=12)
plt.ylabel('API Endpoints', fontsize=12)
plt.tight_layout()

# to show the graph
plt.show()


