with open('pets.txt', 'r') as file:
    content = file.read()

print(content)
words = content.split()
print(len(words))
