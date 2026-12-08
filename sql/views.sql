
-- =====================================================
-- PROJECT: AI FAILURE PREDICTION
-- SQL ANALYTICAL VIEWS
-- Database: ai_failure_db
-- =====================================================

USE ai_failure_db;


-- 1. Overall Machine Failure Summary

CREATE OR REPLACE VIEW vw_failure_summary AS
SELECT
    COUNT(*) AS total_machines,
    SUM(failure) AS failed_machines,
    COUNT(*) - SUM(failure) AS healthy_machines,
    ROUND(AVG(failure) * 100, 2) AS failure_rate
FROM machine_data;


-- 2. Failure Analysis by Machine Type

CREATE OR REPLACE VIEW vw_machine_type_analysis AS
SELECT
    machine_type,
    COUNT(*) AS total_machines,
    SUM(failure) AS failures,
    ROUND(AVG(failure) * 100, 2) AS failure_rate
FROM machine_data
GROUP BY machine_type;


-- 3. High Tool-Wear Machine Analysis

CREATE OR REPLACE VIEW vw_high_wear_machines AS
SELECT
    machine_id,
    machine_type,
    tool_wear,
    rotational_speed,
    torque,
    failure
FROM machine_data
WHERE tool_wear >= 200
ORDER BY tool_wear DESC;


-- =====================================================
-- VERIFY THE VIEWS
-- =====================================================

SELECT * FROM vw_failure_summary;

SELECT * FROM vw_machine_type_analysis;

SELECT * FROM vw_high_wear_machines
LIMIT 10;


-- =====================================================
-- END OF SQL VIEWS
-- =====================================================
