import os

if not os.path.isfile('weed.py'):
    print("File does not exist")
else:
    with open('weed.py', 'r') as file, open('seed.py', 'w') as file2:
        for line in file:
            file2.write(line.upper())
