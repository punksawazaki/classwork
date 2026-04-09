import random
import time

def logStream():
    labels = ["ERROR", "WARNING", "INFO", "FATAL"]
    services = ["System Log", "Security Log", "Security Log", "Transaction Log", "Access Log", "Network Log"]
    eventID = 1

    while True:
        yield f"[{time.ctime()}] [Event ID: {eventID}] {random.choice(labels)}: {random.choice(services)}"
        eventID += 1
        time.sleep(1)

try:
    for log in logStream():
        print(log)
except KeyboardInterrupt:
    print("\nStream stopped by the USER")
