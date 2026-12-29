# Write a lambda function which accepts three numbers and returns largest number

Largest = lambda No1, No2, No3: No1 if No1 > No2 and No1 > No3 else (No2 if No2 > No3 else No3)


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    num3 = int(input("Enter third number: "))

    Result = Largest(num1, num2, num3)

    print("Largest number is:", Result)


if __name__ == "__main__":
    main()


Output:
Enter first number: 15
Enter second number: 20
Enter third number: 25
Largest number is: 25
