def read_csv(file_path):
    import csv

    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    
    return data

def append_csv(file_path, new_data):
    import csv

    # Read existing data from the CSV file
    existing_data = read_csv(file_path)

    # Append new data to the existing data
    existing_data.extend(new_data)

    # Get the fieldnames from the first row of the existing data
    if existing_data:
        fieldnames = existing_data[0].keys()
    else:
        fieldnames = new_data[0].keys() if new_data else []

    # Write the combined data back to the CSV file
    with open(file_path, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_data)


new_invoice_data = [
    {'invoice_id': 'INV_105', 'vendor_name': 'Amazon', 'amount': '400.00', 'status': 'PENDING'},
    {'invoice_id': 'INV_106', 'vendor_name': 'Google', 'amount': '500.00', 'status': 'PENDING'},
]
append_csv('data/invoices.csv', new_invoice_data)