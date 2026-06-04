#  End-to-End App Telemetry & Server Analytics Platform

##  Project Overview
This project is a complete Data Engineering and Analytics pipeline that simulates, stores, and visualizes backend server logs. Designed with a Site Reliability Engineering (SRE) mindset, it acts as a **Command Center** to monitor API health, track server crashes (500 errors), and analyze system latency in a simulated live environment.

##  Tech Stack & Tools
* **Data Generation (Fake Server):** Python (`Faker`, `mysql-connector`)
* **Exploratory Data Analysis (EDA):** Python (`Pandas`, `NumPy`, `Matplotlib`, `Seaborn`)
* **Database Engineering:** MySQL (Star Schema Architecture)
* **Data Visualization:** Power BI (DAX, Interactive Filtering, UI/UX Design)

##  Architecture Flow
1. **The Telemetry Engine:** A custom Python script simulates real-time user traffic, generating thousands of API requests with varying HTTP statuses and response times.
2. **Real-Time ETL Pipeline:** The script continuously pushes this live log data into a structured MySQL relational database.
3. **Analytical Pre-processing:** Python (Pandas/NumPy) is used to calculate critical metrics like **P95 Latency** to identify API bottlenecks before dashboard deployment.
4. **The Command Center:** A dark-themed, highly interactive Power BI dashboard visualizes the data, highlighting peak server loads, device-wise traffic, and exact failing API endpoints.

##  Database Schema (Star Schema)
The MySQL database is optimized for analytical querying using a Star Schema model:
* **Fact Table:** `Fact_Logs` (Tracks timestamp, status_code, and response_time_ms)
* **Dimension Table 1:** `Dim_Users` (Tracks device_type, os_version, and location)
* **Dimension Table 2:** `Dim_Endpoints` (Tracks api_route and http_method)

##  Dashboard Preview
<img width="898" height="499" alt="image" src="https://github.com/user-attachments/assets/c934e23d-44c0-4525-849a-479c8644126e" />




##  Key Business Insights Extracted
* Identified that the `/api/search` route suffers from high P95 latency (bottleneck).
* Tracked the exact volume of `500 Internal Server Errors` to help developers pinpoint failing HTTP methods.
* Visualized request volume over time to identify peak traffic hours for server scaling.
