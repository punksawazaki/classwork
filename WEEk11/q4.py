numbers = [12, 24, 900, 246, 83, 8, 51, 58, 32]

filteredNumbers = list(filter(lambda x: x > 50, numbers))

print(filteredNumbers)

MyDict = {
    "Ali jr": 20,
    "Vali jr": 24,
    "Ali sr": 59,
    "Vali sr": 84
}

seniors = dict(filter(lambda x: x[1] > 50, MyDict.items()))
print(seniors)