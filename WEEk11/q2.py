def infFibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = infFibonacci()

for _ in range(10):
    print(next(fib), end=" ")
print()
