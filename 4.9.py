import csv

print("GRAPHIC DESIGNERS")
print("=================")

with open('it_company.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row['Job Title'] == 'Graphic Designer':
            print(f"{row['First Name']} {row['Last Name']},{row['Email']}")
