
import pandas as pd
from sqlalchemy import text
from db_connection import engine


def get_failure_summary():
    query = """
        SELECT
            COUNT(*) AS total_machines,
            SUM(failure) AS failed_machines,
            ROUND(AVG(failure) * 100, 2) AS failure_rate
        FROM machine_data
    """
    return pd.read_sql(text(query), engine)


def get_machine_type_analysis():
    query = """
        SELECT
            machine_type,
            COUNT(*) AS total_machines,
            SUM(failure) AS failures,
            ROUND(AVG(failure) * 100, 2) AS failure_rate
        FROM machine_data
        GROUP BY machine_type
        ORDER BY failure_rate DESC
    """
    return pd.read_sql(text(query), engine)


def get_high_wear_machines():
    query = """
        SELECT machine_id, machine_type, tool_wear, failure
        FROM machine_data
        WHERE tool_wear >= 200
        ORDER BY tool_wear DESC
        LIMIT 10
    """
    return pd.read_sql(text(query), engine)
