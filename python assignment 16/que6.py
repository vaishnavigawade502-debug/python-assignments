#Write a program which accepts a number from the user and checks whether that number is positive, negative or zero.

def ChkNum(No):
    if No > 0:
        print("Positive Number")
    elif No < 0:
        print("Negative Number")
    else:
        print("Zero")


def main():
    num = int(input("Enter a number: "))

    ChkNum(num)


if __name__ == "__main__":
    main()

Output:
Enter a number: 34
Positive Number

Enter a number: -98
Negative Number
