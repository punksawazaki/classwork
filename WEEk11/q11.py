#   4.3.8 LAB Character frequency histogram

def getFrequencies(filename):
    frequencies = {}

    with open(filename, 'r') as file:
        for line in file:
            for char in line.lower():
                if char.isalpha():
                    frequencies[char] = frequencies.get(char, 0) + 1

    return dict(sorted(frequencies.items()))

for key, value in getFrequencies('logs.txt').items():
    print(f"{key} -> {value}")