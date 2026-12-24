#write a program which accepts one number and prints count of digits  in that number
def CountDigit(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():
    num = int(input("Enter a number: "))

    result = CountDigit(num)

    print("Count of digits is:", result)

if __name__ == "__main__":
    main()

Output:
Enter a number: 123456
Count of digits is: 6


