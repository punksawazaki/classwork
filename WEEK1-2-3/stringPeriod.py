

def f2(string):
    result = []
    n = len(string)

    for i in range(1, n+1):
        pattern = string[0:i]

        expected = ""
        while len(expected) < n:
            expected += pattern

        print("Exp", expected)
        print("Mul", pattern * (1 + len(string) // i) )
        print("Str", string)

        if expected[:n] == string:
            result.append(i)

    return result


if __name__ == "__main__":
    print(f2("abcabca"))