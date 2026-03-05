def mileToKm(mile):
    return mile * 1.60934

def kmToMile(km):
    return km * 0.621371

length = 1000 # Km

print(mileToKm(kmToMile(length)))