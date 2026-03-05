import mypackage.geometry as geom
import mypackage.statistics as stat

def main():
    r = int(input("Input the radius of a circle: "))
    print(f"Area of the circle is: {geom.area_circle(r)}\n")

    l = int(input("Enter the length of a rectangle: "))
    w = int(input("Enter the width of a rectangle: "))
    print(f"Area of the rectangle is: {geom.area_rectangle(l, w)}\n" )

    numbers = []
    n = int(input("How many numbers do you want in your array: "))
    print("Enter the numbers for your array")
    for i in range(n):
        numbers.append(int(input(f"{i+1}. ")))

    print(f"Average of the numbers: {stat.average(numbers)}")
    print(f"Maximum of the numbers: {stat.maximum(numbers)}\n")

if __name__ == "__main__":
    main()