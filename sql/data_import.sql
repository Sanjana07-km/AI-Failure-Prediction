
-- =====================================================
-- PROJECT: AI FAILURE PREDICTION
-- DATA CLEANING AND IMPORT
-- Database: ai_failure_db
-- =====================================================

USE ai_failure_db;


-- 1. Remove duplicate records while creating
--    the cleaned dataset

CREATE TABLE IF NOT EXISTS ai4i2020_clean AS
SELECT DISTINCT *
FROM ai4i2020;


-- 2. Check cleaned dataset record count

SELECT COUNT(*) AS total_clean_records
FROM ai4i2020_clean;


-- 3. Transfer cleaned records into machine_data

INSERT INTO machine_data (
    machine_id,
    machine_type,
    air_temperature,
    process_temperature,
    rotational_speed,
    torque,
    tool_wear,
    failure
)
SELECT
    UDI,
    Type,
    Air_temperature_K,
    Process_temperature_K,
    Rotational_speed_rpm,
    Torque_Nm,
    Tool_wear_min,
    Machine_failure
FROM ai4i2020_clean;


-- 4. Verify machine data

SELECT COUNT(*) AS total_machine_records
FROM machine_data;


-- 5. Preview imported records

SELECT *
FROM machine_data
LIMIT 10;


-- 6. Verify duplicate machine IDs

SELECT
    machine_id,
    COUNT(*) AS record_count
FROM machine_data
GROUP BY machine_id
HAVING COUNT(*) > 1;


-- =====================================================
-- END OF DATA IMPORT SCRIPT
-- =====================================================
