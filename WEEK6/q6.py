def findSubs(text, pattern):
    result = []

    for i in range(len(text)):
        if text[i:i+len(pattern)] == pattern[:]: 
            result.append(i)

    return result

if __name__ == "__main__":
    print(findSubs("abracadabra", "abra"))