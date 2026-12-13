# import FastAPI and create an instance of the FastAPI class
from fastapi import FastAPI
app = FastAPI()

# Get invoices from a CSV file and return them as a JSON response
@app.get("/invoices")
def get_invoices():
    return read_from_csv('data/invoices.csv')

@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: int):
    invoices = read_from_csv('data/invoices.csv')
    for invoice in invoices:
        if int(invoice['id']) == invoice_id:
            return invoice
    return {"error": "Invoice not found"}

# create a function to read invoices from a CSV file and return them as a list of dictionaries
def read_from_csv(file_path):
    import csv
    with open(file_path, mode='r') as file:
        csv_reader = csv.DictReader(file)
        invoices = [row for row in csv_reader]
    return invoices