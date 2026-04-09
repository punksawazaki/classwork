def brute(text, pattern):
    n = len(text)
    m = len(pattern)

    indexes = []

    for i in range(n):
        print(f"Iteration {i}: ", end="")
        if text[i:i+m] == pattern:
            print("Found")
            indexes.append(i)
        else:
            print("Not found")

    return indexes

def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    length = 0  # length of the previous longest prefix suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0: return 0
    
    lps = compute_lps(pattern)
    i = 0  # index for text
    j = 0  # index for pattern
    indices = []

    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == m:
            indices.append(i - j)
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return indices

        
text = "ABABDABACDABABCABAB"
pattern = "ABABCABAB"

print(kmp_search(text, pattern))