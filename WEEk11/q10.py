def filterFile(filename):
    with open(filename, 'r') as file:
        headers = file.readline().strip().split(',')
        for line in file:
            _, age = line.split(',')
            if int(age) > 30:
                yield line

for filetered in filterFile('people.csv'):
    print(filetered, end="")
