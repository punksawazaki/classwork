def wordFrequency(sentence):
    words = sentence.lower().split()

    frequency = {}

    for word in words:
        if word not in frequency.keys():
            frequency[word] = 1
        else:
            frequency[word] += 1

    

    return dict(sorted(frequency.items(), key=lambda item: item[1], reverse=True))

if __name__ == "__main__":
    print(wordFrequency("Python is great and python is is is easy"))