# Write a program which accepts length and width of rectangle and prints area

def Area(Length, Width):
    return Length * Width


def main():
    L = float(input("Enter length: "))
    W = float(input("Enter width: "))

    Result = Area(L, W)

    print("Area of rectangle is:", Result)


if __name__ == "__main__":
    main()

Output:
Enter length: 12
Enter width: 3
Area of rectangle is: 36.0

