#   4.3.9 LAB Sorted character frequency histogram


def getFrequencies(filename):
    frequencies = {}

    with open(filename, 'r') as file:
        for line in file:
            for char in line.lower():
                if char.isalpha():
                    frequencies[char] = frequencies.get(char, 0) + 1

    return dict(sorted(frequencies.items(), key=lambda item: item[1], reverse=True))

def saveFrequencies(newName):
    with open(newName, 'w') as file:
        for key, value in getFrequencies(filename).items():
            file.write(f"{key} -> {value}\n")


filename = 'logs.txt'
name, _ = filename.split('.')
newName = name + '.hist'

saveFrequencies(newName)
print(f"Frequencies are saved into {newName}")