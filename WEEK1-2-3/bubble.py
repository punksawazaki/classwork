def bubbleSort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(i+1, n):
            if arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]

def analyze_scores(scores: list) -> dict:
    bubbleSort(scores)
    avg = 0
    count = 0

    for score in scores:
        avg += score
    avg /= len(scores)

    for score in scores:
        if score > avg:
            count+=1

    stats = {"average": avg,
             "highest": scores[-1],
             "lowest": scores[0],
             "above_average_count": count
             }
    
    return stats

def main():
    arr = [4, 7, 6, 1, 9, 0, 8, 3, 2, -100]
    

    print(analyze_scores(arr))

if __name__ == "__main__":
    main()