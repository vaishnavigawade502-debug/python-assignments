# Write a program which accepts one number and prints binary equivalent
def Binary(No):
    Bin = ""

    while No > 0:
        Rem = No % 2
        Bin = str(Rem) + Bin
        No = No // 2

    return Bin
def main():
    num = int(input("Enter a number: "))

    Result = Binary(num)

    print("Binary equivalent is:", Result)

if __name__ == "__main__":
    main()

Output:
Enter a number: 23
Binary equivalent is: 10111

Enter a number: 11
Binary equivalent is: 1011
