def countVowels(string):
    count = 0
    vowels = "aeiouAEIOU"

    for char in string:
        if char in vowels:
            count += 1

    return count

print(countVowels("hello world"))