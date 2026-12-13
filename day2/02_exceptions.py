def read_csv(file_path):
    import csv
    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data

csv_list_data = read_csv('data/invoices.csv')
#print(csv_list_data)
sum = 0
for row in csv_list_data:
    try:    
        sum += float(row['amount'])
    except ValueError:
        print(f"Invalid amount value in row: {row}")
print(f"Total: {sum}")