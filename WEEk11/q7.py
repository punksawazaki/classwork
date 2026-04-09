def readFile(filename):
    with open(filename, 'r') as file:
        for line in file:
            yield line.strip()

def filterLine(lines):
    for line in lines:
        if "ERROR" in line:
            yield line

def upperLines(lines):
    for line in lines:
        yield line.upper()

lines = readFile('logs.txt')
filtered = filterLine(lines)
uppercased = upperLines(filtered)

for result in uppercased:
    print(result)