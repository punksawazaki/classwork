def count_letters(text):
    counter = {}

    for letter in text:
        if letter in counter:
            counter[letter] += 1
        else:
            counter[letter] = 1

    print(counter)

count_letters("apple")