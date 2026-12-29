# Write a lambda function which accepts one number and returns cube of that number.

Cube = lambda No: No * No * No

def main():
    num = int(input("Enter a number: "))

    Result = Cube(num)

    print("Cube is:", Result)


if __name__ == "__main__":
    main()


Output:
Enter a number: 3
Cube is: 27
