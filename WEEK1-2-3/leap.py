def isLeap(year):
    return (year % 4 == 0 and not year % 100 == 0) or (year % 400 == 0)

def daysInMonth(year, month):
    conversionTable = {
        1: 31,
        2: 29 if isLeap(year) else 28,
        3: 31,
        4: 30,
        5: 31,
        6: 30,
        7: 31,
        8: 31,
        9: 30,
        10: 31,
        11: 30,
        12: 31
    }

    return conversionTable[month]


while(True):
    try:
        year = int(input("Enter a year: "))
        month = int(input("Enter a month: "))

        if month > 12 or month < 1:
            print("Month should be in range of 1-12")
            continue

        print(f"There are {daysInMonth(year, month)} days")
        break
    except ValueError:
        print("Inputs should be integers!")

# if(isLeap(year)):
#     print("It is a leap year.")
# else:
#     print("It is not a leap year.")