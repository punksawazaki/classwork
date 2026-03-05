def analyze(numbers):
    total = 0

    stats = {
        "max": numbers[0],
        "min": numbers[0],
        "average": 0,
        "even_count": 0,
        "odd_count": 0
    }

    for number in numbers:
        total += number

        if number > stats["max"]:
            stats["max"] = number
        if number < stats["min"]:
            stats["min"] = number

        if number % 2 == 0:
            stats["even_count"] += 1
        else:
            stats["odd_count"] += 1

    stats["average"] = total / len(numbers)

    return stats

print(analyze([1,2,3,4])) # Output: {'max': 4, 'min': 1, 'average': 2.5, 'even_count': 2, 'odd_count': 2}