def process(filename):
    with open(filename, 'r') as file:
        yield from (line.upper() for line in file if "ERROR" in line)

for error in process('logs.txt'):
    print(error, end="")
