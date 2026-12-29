# Write a lambda function which accepts one number and returns True if number is odd otherwise False

Odd = lambda No: No % 2 != 0

def main():
    num = int(input("Enter a number: "))

    Result = Odd(num)

    print(Result)


if __name__ == "__main__":
    main()



Output:
Enter a number: 41
True

Enter a number: 22
False
