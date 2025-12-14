with open('powers.txt', 'w') as file:
    for i in range(1, 101):
        line = f"{i},{i**2},{i**3}"
        print(line)
        file.write(line + "\n")
