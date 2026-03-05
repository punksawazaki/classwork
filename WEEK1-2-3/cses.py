def f2(string):
    result = []
    n = len(string)

    for i in range(1, n + 1):
        pattern = string[:i]

        expected = pattern * (1 + len(string) // i)

        if expected[:n] == string:
            result.append(i)

    return result


if __name__ == "__main__":
    s = input().strip()
    ans = f2(s)
    print(*ans)