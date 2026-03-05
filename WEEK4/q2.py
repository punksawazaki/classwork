def change(data):
    data[0] = 100
    data = [1, 2, 3]
    return data

lst = [5, 6, 7]
result = change(lst)

print(lst) # Output: [100, 6, 7]. Because we changed the first element at line 2, when we called the function change.
print(result) # Output: [1, 2, 3]. Because we assigned [1, 2, 3] at line 3, when we called the function change.