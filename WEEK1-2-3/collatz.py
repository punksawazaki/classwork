c0 = int(input("Enter a number: "))
steps = 0

if c0 > 0:
    print("\nProcessing:")
    while(c0 != 1):
        if c0 % 2 == 0:
            c0 = c0 // 2
        else:
            c0 = 3 * c0 + 1

        print(c0)
        steps += 1

else:
    print("Input non-negative and non-zero number")

print(f"Steps: {steps}")