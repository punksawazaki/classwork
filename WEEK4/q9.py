def mystery(lst):
    lst = lst[::-1]
    lst.append(100)
    return lst

numbers = [1,2,3]
result = mystery(numbers)

print(numbers) # Output: [1, 2, 3]. This is original unedited numbers list
print(result)  # Output: [3, 2, 1, 100]. Line 2 reverses the list, Line 3 appends 100 to the end