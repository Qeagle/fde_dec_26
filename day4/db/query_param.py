# pip install psycopg   >> postgresql driver
# pip install dotenv    >> read environment variables from .env file
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

database_url = os.getenv("DATABASE_URL")
# connct to the database using psycopg
import psycopg
from psycopg.rows import dict_row  # return each row as a dictionary

invoice_val= "INV-101"

# connect --> cursor --> execute --> fetch / action
with psycopg.connect(database_url, row_factory=dict_row) as conn:
    with conn.cursor() as cursor:
        # parameters must be a tuple, so keep the trailing comma
        cursor.execute(
            "SELECT * FROM invoices WHERE invoice_id = %s",
            (invoice_val,),
        )
        row = cursor.fetchone()

print(row)
