
CREATE DATABASE IF NOT EXISTS telemetry_db;
USE telemetry_db;


CREATE TABLE Dim_Users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    device_type VARCHAR(50),
    os_version VARCHAR(50),
    location VARCHAR(100)
);


CREATE TABLE Dim_Endpoints (
    endpoint_id INT PRIMARY KEY AUTO_INCREMENT,
    api_route VARCHAR(255),
    http_method VARCHAR(10)
);


CREATE TABLE Fact_Logs (
    log_id INT PRIMARY KEY AUTO_INCREMENT,
    timestamp DATETIME,
    user_id INT,
    endpoint_id INT,
    status_code INT,
    response_time_ms INT,
    FOREIGN KEY (user_id) REFERENCES Dim_Users(user_id),
    FOREIGN KEY (endpoint_id) REFERENCES Dim_Endpoints(endpoint_id)
);

