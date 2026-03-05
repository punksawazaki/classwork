from random import randint

numbers = []

for _ in range(5):
    numbers.append(randint(10, 50))

print(f"The list of numbers: {numbers}")
print(f"Max: {max(numbers)}")
print(f"Average: {sum(numbers)/len(numbers)}")