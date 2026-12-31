#Write a program which contains one function named as ChkNum() which accepts one parameter as a number. If the number is even, then it should display "Even number"; otherwise, display "Odd number" on the console.

def ChkNum(No):
    if No % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


def main():
    num = int(input("Enter a number: "))

    ChkNum(num)


if __name__ == "__main__":
    main()


Output:
Enter a number: 12
Even number

Enter a number: 11
Odd number
