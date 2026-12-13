from fastapi import FastAPI, HTTPException

app = FastAPI()

# create a DELETE endpoint to delete an invoice from a CSV file
@app.delete("/invoices/{invoice_id}")
def delete_invoice(invoice_id: str):
    deleted_invoice = delete_from_csv('data/invoices.csv', invoice_id)
    print(f"Deleted invoice with ID: {invoice_id}")
    if deleted_invoice:
        return {"message": "Invoice deleted from CSV file"}
    else:
        raise HTTPException(status_code=404, detail="Invoice not found")

# invoive_id is a string, but we need to convert it to an integer for comparison
def delete_from_csv(file_path, invoice_id):
    import csv
    invoices = []
    invoice_found = False
    with open(file_path, mode='r') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            if row['invoice_id'] != invoice_id:
                invoices.append(row)
            else:
               invoice_found = True

    with open(file_path, mode='w', newline='') as file:
        fieldnames = ['invoice_id', 'vendor_name', 'amount', 'status']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(invoices)

    return invoice_found