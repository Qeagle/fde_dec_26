# placeholder for writing to PostgreSQL, reading from PostgreSQL, updating PostgreSQL, deleting from PostgreSQL
from psycopg.rows import dict_row
from database import connect_to_database

conn = connect_to_database()

# the column is named vendor, but the Invoice model expects vendor_name
SELECT_INVOICES = "SELECT invoice_id, vendor AS vendor_name, amount, status FROM invoices"

def read_invoice(invoice_id):
    try:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                SELECT_INVOICES + " WHERE invoice_id = %s", (invoice_id,)
            )
            row = cursor.fetchone()
            print(type(row))
            if row:
                return row
            else:
                return None
    except Exception as e:
        print(f"Error occurred while reading invoice: {e}")
        return None

def read_invoices():
    try:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(SELECT_INVOICES)
            rows = cursor.fetchall()
            print(f"Fetched {len(rows)} invoices from the database.")
            return rows
    except Exception as e:
        print(f"Error occurred while reading invoices: {e}")
        return []
