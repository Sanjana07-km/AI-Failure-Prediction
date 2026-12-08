
import os
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME", "ai_failure_db")
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT COUNT(*) FROM machine_data")
            )
            print("Database connected successfully!")
            print("Machine records:", result.scalar())
            return True
    except Exception as error:
        print("Database connection failed:", error)
        return False


if __name__ == "__main__":
    test_connection()
