import csv

with open('clothing.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        price = float(row['Price'])
        stock = int(row['Stock_Quantity'])
        if price < 60 and stock < 40:
            print(f"{row['Product_Name']}, Price: {price}, Stock: {stock}")
