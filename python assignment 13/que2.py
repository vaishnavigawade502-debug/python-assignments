# Write a program which accepts radius of circle and prints area of circle

def Area(Radius):
    return 3.14 * Radius * Radius


def main():
    R = float(input("Enter radius: "))

    Result = Area(R)

    print("Area of circle is:", Result)


if __name__ == "__main__":
    main()


Output:
Enter radius: 5
Area of circle is: 78.5

