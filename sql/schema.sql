
-- =====================================================
-- PROJECT: AI FAILURE PREDICTION & MACHINE ANALYTICS
-- DATABASE SCHEMA
-- Database: ai_failure_db
-- MySQL Version: 8.0
-- =====================================================

-- 1. Create Database
CREATE DATABASE IF NOT EXISTS ai_failure_db;

USE ai_failure_db;


-- 2. Original AI4I Dataset Table
CREATE TABLE IF NOT EXISTS ai4i2020 (
    UDI INT,
    Product_ID VARCHAR(20),
    Type VARCHAR(10),
    Air_temperature_K FLOAT,
    Process_temperature_K FLOAT,
    Rotational_speed_rpm INT,
    Torque_Nm FLOAT,
    Tool_wear_min INT,
    Machine_failure TINYINT,
    TWF TINYINT,
    HDF TINYINT,
    PWF TINYINT,
    OSF TINYINT,
    RNF TINYINT
);


-- 3. Cleaned Dataset Table
CREATE TABLE IF NOT EXISTS ai4i2020_clean (
    UDI INT,
    Product_ID VARCHAR(20),
    Type VARCHAR(10),
    Air_temperature_K FLOAT,
    Process_temperature_K FLOAT,
    Rotational_speed_rpm INT,
    Torque_Nm FLOAT,
    Tool_wear_min INT,
    Machine_failure TINYINT,
    TWF TINYINT,
    HDF TINYINT,
    PWF TINYINT,
    OSF TINYINT,
    RNF TINYINT
);


-- 4. Machine Data Table
CREATE TABLE IF NOT EXISTS machine_data (
    machine_id INT PRIMARY KEY,
    machine_type VARCHAR(10),
    air_temperature FLOAT,
    process_temperature FLOAT,
    rotational_speed INT,
    torque FLOAT,
    tool_wear INT,
    failure TINYINT
);


-- 5. Maintenance History Table
CREATE TABLE IF NOT EXISTS maintenance_history (
    maintenance_id INT PRIMARY KEY AUTO_INCREMENT,
    machine_id INT,
    maintenance_date DATE,
    maintenance_type VARCHAR(100),
    description TEXT,
    downtime_hours FLOAT,
    maintenance_cost DECIMAL(10,2),

    CONSTRAINT fk_machine
        FOREIGN KEY (machine_id)
        REFERENCES machine_data(machine_id)
);

-- =====================================================
-- END OF DATABASE SCHEMA
-- =====================================================
