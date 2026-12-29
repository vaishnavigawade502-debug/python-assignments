# Write a lambda function which accepts one number and returns True if number is even otherwise False

Even = lambda No: No % 2 == 0

def main():
    num = int(input("Enter a number: "))

    Result = Even(num)

    print(Result)


if __name__ == "__main__":
    main()

Output:
Enter a number: 24
True
Enter a number: 31
False
