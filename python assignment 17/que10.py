#Write a program which accepts a number from the user and returns the addition of digits in that number.

def SumDigits(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum

def main():
    print("Enter number:")
    Value = int(input())

    Ret = SumDigits(Value)
    print("Addition of digits:", Ret)

if __name__ == "__main__":
    main()


Output:
Enter number:
156789003
Addition of digits: 39
