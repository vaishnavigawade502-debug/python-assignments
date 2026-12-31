#Write a program which contains one function named as Add() which accepts two numbers from the user and returns the addition of those two numbers.

def Add(No1, No2):
    Sum = No1 + No2
    return Sum


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    Result = Add(num1, num2)

    print("Addition is:", Result)


if __name__ == "__main__":
    main()


Output:
Enter first number: 34
Enter second number: 4
Addition is: 38
