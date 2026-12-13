def read_csv(file_path):
    import csv
    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if(row['amount'] != ''):  # Check if the 'amount' field is not empty
                data.append(row)
    return data

csv_list_data = read_csv('data/invoices.csv')
#print(csv_list_data)
for row in csv_list_data:
    print(row['amount'])