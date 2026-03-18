import csv

file_path = 'stocks.csv'

with open(file_path, 'r') as file:
    reader = csv.reader(file)
    first_column = [row[0] for row in reader]
    
    
print(first_column)
