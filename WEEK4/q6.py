def filter_numbers(numbers):
    filtered = []
    for number in numbers:
        if number % 2 == 0 and not number % 4 == 0:
            filtered.append(number)
    
    return filtered

nums = [1,2,3,4,6,8,10]
print(filter_numbers(nums))