
-- =====================================================
-- PROJECT: AI FAILURE PREDICTION
-- MACHINE FAILURE ANALYSIS QUERIES
-- Database: ai_failure_db
-- =====================================================

USE ai_failure_db;


-- 1. Overall Machine Failure Distribution

SELECT
    CASE
        WHEN failure = 1 THEN 'Failed'
        ELSE 'Healthy'
    END AS machine_status,
    COUNT(*) AS total_machines
FROM machine_data
GROUP BY failure;


-- 2. Overall Failure Rate

SELECT
    COUNT(*) AS total_machines,
    SUM(failure) AS failed_machines,
    ROUND(AVG(failure) * 100, 2) AS failure_rate
FROM machine_data;


-- 3. Failure Rate by Machine Type

SELECT
    machine_type,
    COUNT(*) AS total_machines,
    SUM(failure) AS failures,
    ROUND(AVG(failure) * 100, 2) AS failure_rate
FROM machine_data
GROUP BY machine_type
ORDER BY failure_rate DESC;


-- 4. Top 10 Machines with Highest Tool Wear

SELECT
    machine_id,
    machine_type,
    tool_wear,
    failure
FROM machine_data
ORDER BY tool_wear DESC
LIMIT 10;


-- 5. Failure Rate by Tool Wear Category

SELECT
    CASE
        WHEN tool_wear < 100 THEN 'Low Wear'
        WHEN tool_wear BETWEEN 100 AND 199 THEN 'Medium Wear'
        ELSE 'High Wear'
    END AS wear_category,
    COUNT(*) AS total_machines,
    SUM(failure) AS failures,
    ROUND(AVG(failure) * 100, 2) AS failure_rate
FROM machine_data
GROUP BY wear_category
ORDER BY failure_rate DESC;


-- 6. Average Parameters:
-- Failed vs Healthy Machines

SELECT
    CASE
        WHEN failure = 1 THEN 'Failed'
        ELSE 'Healthy'
    END AS machine_status,
    ROUND(AVG(air_temperature), 2) AS avg_air_temperature,
    ROUND(AVG(process_temperature), 2) AS avg_process_temperature,
    ROUND(AVG(rotational_speed), 2) AS avg_rotational_speed,
    ROUND(AVG(torque), 2) AS avg_torque,
    ROUND(AVG(tool_wear), 2) AS avg_tool_wear
FROM machine_data
GROUP BY failure;


-- 7. Maintenance Cost and Downtime Analysis

SELECT
    maintenance_type,
    COUNT(*) AS maintenance_count,
    ROUND(SUM(downtime_hours), 2) AS total_downtime_hours,
    ROUND(SUM(maintenance_cost), 2) AS total_maintenance_cost
FROM maintenance_history
GROUP BY maintenance_type
ORDER BY total_maintenance_cost DESC;


-- 8. Machine Maintenance History

SELECT
    m.machine_id,
    m.machine_type,
    m.failure,
    h.maintenance_date,
    h.maintenance_type,
    h.description,
    h.downtime_hours,
    h.maintenance_cost
FROM machine_data m
JOIN maintenance_history h
    ON m.machine_id = h.machine_id
ORDER BY h.maintenance_date DESC;


-- 9. Machines with Repeated Maintenance

SELECT
    machine_id,
    COUNT(*) AS maintenance_count,
    SUM(downtime_hours) AS total_downtime,
    SUM(maintenance_cost) AS total_cost
FROM maintenance_history
GROUP BY machine_id
HAVING COUNT(*) > 1
ORDER BY maintenance_count DESC;


-- 10. High Tool-Wear Machines with Failure Status

SELECT
    machine_id,
    machine_type,
    tool_wear,
    torque,
    rotational_speed,
    failure
FROM machine_data
WHERE tool_wear >= 200
ORDER BY tool_wear DESC;


-- =====================================================
-- END OF SQL ANALYSIS QUERIES
-- =====================================================
