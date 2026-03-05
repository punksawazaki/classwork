def longestWord(sentence):
    words = sentence.lower().split()

    longest = words[0]

    for word in words[1:]:
        if len(longest) < len(word):
            longest = word

    return longest

if __name__ == "__main__":
    print(longestWord("Python programming language"))