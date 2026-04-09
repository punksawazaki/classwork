def checkWarnings(filename):
    with open(filename, 'r') as file:
        for line in file:
            if "WARNING" in line:
                yield line


for warning in checkWarnings('logs.txt'):
    print(warning, end="")
