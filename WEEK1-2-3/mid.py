hat_list = [1, 2, 4, 5, 88, 99]

mid = int(input("Enter a number: "))

n = len(hat_list)
if n % 2 == 0:
    hat_list[(n//2) - 1] = mid
hat_list[n//2] = mid

print(hat_list)