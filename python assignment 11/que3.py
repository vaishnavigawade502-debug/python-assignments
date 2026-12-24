#write a program which accepts one number and prints sum of digits

def SumDigit(No):
    Sum = 0
    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum
def main():
    num = int(input("Enter a number: "))

    result = SumDigit(num)

    print("Sum of digits is:", result)

if __name__ == "__main__":
    main()

Output:
Enter a number: 12
Sum of digits is: 3
