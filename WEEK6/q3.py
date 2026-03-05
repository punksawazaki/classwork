from q2 import reverseString

def isPalindrome(string):
    return reverseString(string) == string

if __name__ == "__main__":
    print(isPalindrome("Level"))