data = (1, 2, 3)
new_data = data[:1] + (100,) + data[2:]
data = new_data

print(data)