# pip install psycopg   >> postgresql driver
# pip install dotenv    >> read environment variables from .env file
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

database_url = os.getenv("DATABASE_URL")
import psycopg

def connect_to_database():
    try:
        conn = psycopg.connect(database_url, autocommit=True)  # no transaction left open between requests
        print("Connected to the database successfully!")
        return conn
    except Exception as e:
        print("Error connecting to the database:", e)
        return None

