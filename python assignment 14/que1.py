#write a lambda function which accepts one number and returns square of that number

Square = lambda No: No * No

def main():
    num = int(input("Enter a number: "))

    Result = Square(num)

    print("Square is:", Result)


if __name__ == "__main__":
    main()


Output:
Enter a number: 12
Square is: 144

