# pip install psycopg   >> postgresql driver
# pip install dotenv    >> read environment variables from .env file
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

print(os.getenv("DATABASE_URL"))  # Print the database URL to verify it's loaded correctly  
database_url = os.getenv("DATABASE_URL")
# connct to the database using psycopg
import psycopg

# connect --> cursor --> execute --> fetch / action
with psycopg.connect(database_url) as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT * from invoices WHERE invoice_id = 'INV-101'")
        rows = cursor.fetchall()

for row in rows:
    print(row)
