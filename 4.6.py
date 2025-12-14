filename = input("Enter file name: ")

try:
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
        lines = content.splitlines()
        words = content.split()
        
        print(f"File name: {filename}")
        print(f"Number of lines: {len(lines)}")
        print(f"Number of characters: {len(content)}")
        print(f"Number of words: {len(words)}")
except FileNotFoundError:
    print("File not found.")
