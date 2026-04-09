def getEvens(n):
    for i in range(1, n+1):
        yield i * 2

evens = list(getEvens(5))

print(evens)