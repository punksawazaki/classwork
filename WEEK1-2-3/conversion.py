rate = 12175.52

def usdToUzs(usd):
    return usd * rate

def uzsToUsd(uzs):
    return uzs * 1/rate


balance = int(input("Enter your balance: "))
currency = input("In what currency: ").upper()

if currency == "USD":
    print(f"Your balance in UZS: {usdToUzs(balance)}")
elif currency == "UZS":
    print(f"Your balance in USD: {uzsToUsd(balance)}")
