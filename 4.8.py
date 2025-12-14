with open('files.txt', 'r') as file:
    for line in file:
        filename = line.strip()
        parts = filename.split('.')
        if len(parts) > 1 and len(parts[-1]) == 4:
            print(filename)
