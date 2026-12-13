# Write JSON data from a CSV file

def write_json_from_csv(csv_file, json_file):
    import csv
    import json

    # Read CSV file
    with open(csv_file, mode='r') as csvfile:
        reader = csv.DictReader(csvfile)
        # skip the second column by using a list comprehension to filter out the unwanted column
        data = [row for row in reader]

    # Write JSON file
    with open(json_file, mode='w') as jsonfile:
        json.dump(data, jsonfile, indent=4)

write_json_from_csv('data/invoices.csv', 'data/invoices.json')