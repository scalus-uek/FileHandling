import csv

def write_to_file(filename, row):
    with open(filename, 'a') as file:
        file.write(f"{row['Title']},{row['Author']},{row['Genre']},{row['Year']}\n")

with open('books.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        genre = row['Genre']
        if genre == 'Fantasy':
            write_to_file('books_fantasy.txt', row)
        elif genre == 'Historical':
            write_to_file('books_historical.txt', row)
        elif genre == 'Romance':
            write_to_file('books_romance.txt', row)
        elif genre == 'Classic':
            write_to_file('books_classic.txt', row)
