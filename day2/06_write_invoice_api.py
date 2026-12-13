from fastapi import FastAPI
app = FastAPI()

# create a POST endpoint to write an invoice to a CSV file
@app.post("/invoices")
def write_invoice(invoice: dict):
    return write_to_csv('data/invoices.csv', invoice)

def write_to_csv(file_path, invoice):
    import csv
    with open(file_path, mode='a', newline='') as file:
        fieldnames = ['invoice_id', 'vendor_name', 'amount', 'status']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writerow(invoice)
    return {"message": "Invoice written to CSV file"}