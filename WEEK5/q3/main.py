import calculator as calc

def main():
    a = int(input("Enter a number for A: "))
    b = int(input("Enter a number for B: "))

    print(f"A + B = {calc.add(a, b)}")
    print(f"A - B = {calc.substract(a, b)}")
    print(f"A * B = {calc.multiply(a, b)}")
    print(f"A / B = {calc.divide(a, b)}")

if __name__ == "__main__":
    main()