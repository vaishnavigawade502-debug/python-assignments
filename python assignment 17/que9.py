#Write a program which accepts a number from the user and returns the number of digits in that number.

def CountDigits(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():
    print("Enter number:")
    Value = int(input())

    Ret = CountDigits(Value)
    print("Number of digits:", Ret)

if __name__ == "__main__":
    main()


Output:
Enter number:
5423567890
Number of digits: 10
