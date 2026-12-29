#  Write a lambda function which accepts one number and returns True if divisible by 5.

Divisible = lambda No: No % 5 == 0

def main():
    num = int(input("Enter a number: "))

    Result = Divisible(num)

    print(Result)


if __name__ == "__main__":
    main()


Output:
Enter a number: 45
True

Enter a number: 61
False
