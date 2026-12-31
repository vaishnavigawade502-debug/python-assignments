#Write a program which contains one function that accepts one number from the user and returns True if the number is divisible by 5; otherwise, returns False.

def ChkNum(No):
    if No % 5 == 0:
        return True
    else:
        return False


def main():
    num = int(input("Enter a number: "))

    Result = ChkNum(num)
    print(Result)


if __name__ == "__main__":
    main()


Output:
Enter a number: 45
True

Enter a number: 67
False
