# pip install psycopg   >> postgresql driver
# pip install dotenv    >> read environment variables from .env file
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

database_url = os.getenv("DATABASE_URL")
# connct to the database using psycopg
import psycopg

invoice = {
    "invoice_id": "INV-103",
    "vendor_name": "ABC Ltd",
    "amount": 142500,
    "status": "PENDING",
    "approval": "FINANCE_REVIEW"
}

# connect --> cursor --> execute --> fetch / action
# leaving the "with" block without an error commits the insert
with psycopg.connect(database_url) as conn:
    with conn.cursor() as cursor:
        # %s placeholders are filled in order from the tuple
        cursor.execute(
            """
            INSERT INTO invoices (invoice_id, vendor, amount, status, approval)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (invoice_id) DO NOTHING
            RETURNING *
            """,
            (
                invoice["invoice_id"],
                invoice["vendor_name"],
                invoice["amount"],
                invoice["status"],
                invoice["approval"],
            ),
        )
        # RETURNING gives back the new row, or nothing if the id already exists
        row = cursor.fetchone()

if row:
    print("Inserted:", row)
else:
    print(f"Invoice {invoice['invoice_id']} already exists, nothing inserted")
