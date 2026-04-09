def readLines(filename):
    with open(filename, 'r') as file:
        for line in file:
            yield line

def filterLines(lines):
    for line in lines:
        try:
            parts = line.strip().split(" | ")
            if len(parts) < 3: continue

            time, level, _ = parts
            level = level.strip()

            if level in ["WARNING", "ERROR"]:
                hour = time.split(' ')[1].split(':')[0]
                yield hour, level

        except Exception:
            continue

def analyze(filename):
    counts = {}

    lines = readLines(filename)
    filtered = filterLines(lines)

    for hour, level in filtered:
        if hour not in counts:
            counts[hour] = {"ERROR": 0, "WARNING": 0}
        counts[hour][level] += 1

    results = sorted(counts.items(), key=lambda item: (item[1]["ERROR"] + item[1]["WARNING"]), reverse=True)

    for hour, stats in results:
        print(f"{hour} {stats}")

analyze('logs2.txt')
            
